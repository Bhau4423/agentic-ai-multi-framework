import re

from models.review_finding_model import (
    ReviewFinding
)

from agents.reviewer_agent.review_file_provider import (
    ReviewFileProvider
)

from agents.generator_agent.framework_selector import (
    FrameworkSelector
)


class HallucinationReviewer:

    @staticmethod
    def load_page_getters():

        page_files = (
            ReviewFileProvider
            .get_generated_page_files()
        )

        getters = set()

        if not page_files:

            return getters

        framework = (
            FrameworkSelector.get_framework()
        )

        if framework == "java-selenium":

            pattern = (
                r"public\s+WebElement\s+get_(\w+)\("
            )

        else:

            pattern = (
                r"def\s+(?:enter|click|select|check|uncheck|is)_(\w+)\("
            )

        for page_file in page_files:

            with open(
                page_file,
                "r",
                encoding="utf-8"
            ) as file:

                content = file.read()

            matches = re.findall(
                pattern,
                content
            )

            getters.update(
                matches
            )

        return getters

    @staticmethod
    def review():

        findings = []

        available_getters = (
            HallucinationReviewer.load_page_getters()
        )

        test_files = (
            ReviewFileProvider
            .get_generated_test_files()
        )

        if not test_files:

            return findings

        framework = (
            FrameworkSelector.get_framework()
        )

        if framework == "java-selenium":

            getter_pattern = (
                r"page\.get_(\w+)\("
            )

        else:

            getter_pattern = (
                r"\.(?:enter|click|select|check|uncheck|is)_(\w+)\("
            )

        finding_counter = 1

        for test_file in test_files:

            with open(
                test_file,
                "r",
                encoding="utf-8"
            ) as file:

                content = file.read()

            referenced_getters = set(

                re.findall(
                    getter_pattern,
                    content
                )
            )

            for getter in referenced_getters:

                if getter in available_getters:

                    continue

                findings.append(

                    ReviewFinding(

                        finding_id=
                        f"HAL-{finding_counter:03}",

                        severity=
                        "HIGH",

                        category=
                        "HALLUCINATED_METHOD",

                        file_name=
                        test_file.name,

                        description=
                        (
                            f"Getter not found in generated page objects: "
                            f"get_{getter}()"
                        ),

                        recommendation=
                        "Replace with a valid generated getter.",

                        impacted_component=
                        "Generated Test",

                        auto_fixable=
                        True
                    )
                )

                finding_counter += 1

        return findings