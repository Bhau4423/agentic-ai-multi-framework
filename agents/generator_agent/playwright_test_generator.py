import re
from pathlib import Path

from agents.generator_agent.output_path import (
    OutputPath
)

from agents.generator_agent.playwright_page_generator import (
    PlaywrightPageGenerator
)

from models.semantic_mapping_model import (
    SemanticMapping,
    SemanticElement
)

from agents.generator_agent.wait_generator import (
    WaitGenerator
)

from agents.generator_agent.assertion_generator import (
    AssertionGenerator
)

from agents.generator_agent.generation_manifest import (
    GenerationManifest
)

class PlaywrightTestGenerator:

    @staticmethod
    def sanitize_text(
        text: str
    ):

        if not text:
            return ""

        text = re.sub(
            r"[^A-Za-z0-9 ]",
            " ",
            text
        )

        text = re.sub(
            r"\s+",
            " ",
            text
        )

        return text.strip()

    @staticmethod
    def create_method_name(
        title: str
    ):

        title = (
            PlaywrightTestGenerator
            .sanitize_text(
                title
            )
        )

        words = title.split()

        if not words:
            return "generatedTest"

        method_name = words[0].lower()

        for word in words[1:]:

            method_name += (
                word.capitalize()
            )

        return method_name

    @staticmethod
    def create_class_name(
        scenario_title: str
    ):

        scenario_title = (
            PlaywrightTestGenerator
            .sanitize_text(
                scenario_title
            )
        )

        words = scenario_title.split()

        class_name = ""

        for word in words:

            class_name += (
                word.capitalize()
            )

        if not class_name:

            class_name = (
                "Generated"
            )

        if not class_name.endswith(
            "Test"
        ):

            class_name += "Test"

        return class_name

    @staticmethod
    def get_page_class_name(
        page_name: str
    ):

        if not page_name:

            return "GeneratedPage"

        page_name = (
            page_name.split("|")[0]
            .strip()
        )

        page_name = (
            PlaywrightTestGenerator
            .sanitize_text(
                page_name
            )
        )

        words = page_name.split()

        class_name = ""

        for word in words:

            class_name += (
                word.capitalize()
            )

        if not class_name:

            class_name = (
                "GeneratedPage"
            )

        if not class_name.endswith(
            "Page"
        ):

            class_name += "Page"

        return class_name

    @staticmethod
    def get_safe_element_name(
        element_name: str
    ):

        if not element_name:

            return "unknownElement"

        element_name = re.sub(
            r"[^A-Za-z0-9_]",
            "_",
            element_name
        )

        element_name = re.sub(
            r"_+",
            "_",
            element_name
        )

        element_name = (
            element_name
            .strip()
            .replace(" ", "_")
            .replace("-", "_")
            .replace("[", "_")
            .replace("]", "_")
            .lower()
        )

        element_name = re.sub(r"_+", "_", element_name)

        return element_name.strip("_")
    
    @staticmethod
    def generate_action(
        semantic_element: SemanticElement
    ):

        element_name = (
            PlaywrightTestGenerator
            .get_safe_element_name(
                semantic_element.element_name
            )
        )

        action_type = (
            semantic_element.action_type
            .upper()
        )

        if action_type == "SEND_KEYS":

            return (
                f'login_page.enter_{element_name}("TEST_DATA")'
            )

        if action_type == "CLICK":

            return (
                f'login_page.click_{element_name}()'
            )

        if action_type == "SELECT":

            return (
                f'login_page.select_{element_name}("TEST_DATA")'
            )

        if action_type == "ASSERT":

            return (
                "# Assertion handled later"
            )

        return (
            f"# UNKNOWN ACTION : {action_type}"
        )
    

    @staticmethod
    def generate(
        semantic_mapping: SemanticMapping
    ):

        class_name = (
            PlaywrightTestGenerator.create_class_name(
                semantic_mapping.scenario_title
            )
        )

        method_name = (
            PlaywrightTestGenerator.create_method_name(
                semantic_mapping.scenario_title
            )
        )

        page_class = (
            PlaywrightTestGenerator.get_page_class_name(
                semantic_mapping.page_name
            )
        )

        page_module = (
            PlaywrightPageGenerator
            .to_snake_case(
                page_class
            )
        )

        lines = []

    # -------------------------
    # IMPORTS
    # -------------------------

        lines.append(
            "from playwright.sync_api import expect"
        )

        lines.append(
            f"from pages.{page_module} import {page_class}"
        )

        lines.append("")

    # -------------------------
    # TEST FUNCTION
    # -------------------------

        lines.append(
            f"def test_{method_name}(page):"
        )

        lines.append("")

        lines.append(
            f"    login_page = {page_class}(page)"
        )

        lines.append("")

        # -------------------------
        # INITIAL PAGE WAIT
        # -------------------------

        lines.append(
            '    page.wait_for_load_state("networkidle")'
        )

        lines.append("")

    # -------------------------
    # TEST STEPS
    # -------------------------

        for element in (
            semantic_mapping.matched_elements
        ):

            action_code = (
                PlaywrightTestGenerator.generate_action(
                    element
                )
            )

            if not action_code.startswith(
                "# Assertion"
            ):

                lines.append(
                    f"    {action_code}"
                )

    # -------------------------
    # WAIT
    # -------------------------

                wait_code = WaitGenerator.generate(
                    element.action_type,
                    element.element_name
                )

                if wait_code:

                    lines.append(
                        f"    {wait_code}"
                    )

                lines.append("")

    # -------------------------
    # ASSERTIONS
    # -------------------------

        assertion = AssertionGenerator.generate(
            semantic_mapping.scenario_title,
            semantic_mapping.scenario_type
        )

        lines.append(
            f"    {assertion}"
        )

        lines.append("")    

        return "\n".join(
            lines
        )


    @staticmethod
    def save(
        semantic_mapping: SemanticMapping
    ):

        output_dir = Path(
            f"{OutputPath.get_root()}/tests"
        )

        output_dir.mkdir(
            parents=True,
            exist_ok=True
        )

        class_name = (
            PlaywrightTestGenerator.create_class_name(
                semantic_mapping.scenario_title
            )
        ) 

        file_name = (
            PlaywrightPageGenerator.to_snake_case(
                class_name
            )
            + ".py"
        )

        python_code = (
            PlaywrightTestGenerator.generate(
                semantic_mapping
            )
        )

        file_path = (
            output_dir / file_name
        )

        with open(
            file_path,
            "w",
            encoding="utf-8"
        ) as file:

            file.write(
                python_code
            )

        GenerationManifest.add_test(
            file_name
        )

        return str(
            file_path
        )