import re
from pathlib import Path
from difflib import get_close_matches

from agents.reviewer_agent.review_file_provider import (
    ReviewFileProvider
)

from agents.generator_agent.framework_selector import (
    FrameworkSelector
)


class HallucinationPatchStrategy:

    @staticmethod
    def load_all_getters():

        getters = []

        java_files = (
            ReviewFileProvider
            .get_generated_page_files()
        )

        if not java_files:

            return getters

        framework = (
            FrameworkSelector.get_framework()
        )

        if framework == "java-selenium":

            pattern = (
                r"public WebElement get_(\w+)\("
            )

        else:

            pattern = (
                r"def\s+(?:enter|click|select|check|uncheck|is)_(\w+)\("
            )

        for java_file in java_files:

            with open(
                java_file,
                "r",
                encoding="utf-8"
            ) as file:

                content = file.read()

            matches = re.findall(
                pattern,
                content
            )

            getters.extend(
                matches
            )

        return list(
            set(getters)
        )

    @staticmethod
    def extract_invalid_getter(
        description: str
    ):

        match = re.search(
            r"get_(\w+)\(",
            description
        )

        if match:

            return match.group(1)

        return None

    @staticmethod
    def find_replacement(
        invalid_getter: str
    ):

        getters = (
            HallucinationPatchStrategy
            .load_all_getters()
        )

        if not getters:

            return None

        matches = get_close_matches(
            invalid_getter,
            getters,
            n=1,
            cutoff=0.30
        )

        if matches:

            return matches[0]

        return None

    @staticmethod
    def repair_all(
        content: str
    ):

        getters = (
            HallucinationPatchStrategy
            .load_all_getters()
        )

        if not getters:

            return content

        getter_pattern = (
            r"get_(\w+)\("
        )

        referenced_getters = set(

            re.findall(
                getter_pattern,
                content
            )
        )

        for getter in referenced_getters:

            if getter in getters:

                continue

            replacement = (
                HallucinationPatchStrategy
                .find_replacement(
                    getter
                )
            )

            if not replacement:

                continue

            content = re.sub(
                rf"get_{re.escape(getter)}\(",
                f"get_{replacement}(",
                content
            )

        return content