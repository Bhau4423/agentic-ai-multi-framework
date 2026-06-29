from pathlib import Path
import re

from models.page_object_model import (
    PageObject
)

from agents.generator_agent.output_path import (
    OutputPath
)

from agents.generator_agent.generation_manifest import (
    GenerationManifest
)


class PlaywrightPageGenerator:

    @staticmethod
    def get_clean_page_name(
        page_name: str
    ):

        page_name = (
            page_name.split("|")[0]
            .strip()
        )

        words = (
            page_name
            .replace("-", " ")
            .replace("_", " ")
            .split()
        )

        class_name = ""

        for word in words:

            class_name += (
                word.capitalize()
            )

        if not class_name.endswith(
            "Page"
        ):

            class_name += "Page"

        return class_name

    @staticmethod
    def get_field_name(
        element_name: str
    ):

        element_name = (
            element_name
            .strip()
            .replace(" ", "_")
            .replace("-", "_")
            .replace("[", "_")
            .replace("]", "_")
            .lower()
        )

    # Replace all non-alphanumeric characters with "_"
        element_name = re.sub(
            r"[^a-z0-9_]",
            "_",
            element_name
        )

    # Collapse multiple underscores into one
        element_name = re.sub(
            r"_+",
            "_",
            element_name
        )

    # Remove leading/trailing underscores
        return element_name.strip("_")
    
    @staticmethod
    def to_pascal_case(
        text: str
    ):

        words = (
            text
            .replace("_", " ")
            .replace("-", " ")
            .split()
        )

        result = ""

        for word in words:

            result += (
                word.capitalize()
            )

        return result

    @staticmethod
    def to_snake_case(
        text: str
    ):

        text = re.sub(
            r"(.)([A-Z][a-z]+)",
            r"\1_\2",
            text
        )

        text = re.sub(
            r"([a-z0-9])([A-Z])",
            r"\1_\2",
            text
        )

        return text.lower()

    @staticmethod
    def get_locator(
        locator_type: str,
        locator_value: str
    ):

        if not locator_type or not locator_value:

            return None

        locator_type = (
            locator_type.lower()
        )

        if locator_type == "id":

            return (
                f'#{locator_value}'
            )

        elif locator_type == "name":

            return (
                f'[name="{locator_value}"]'
            )

        elif locator_type == "css_selector":

            return locator_value

        elif locator_type == "xpath":

            return (
                f'xpath={locator_value}'
            )

        return None

    @staticmethod
    def generate(
        page_object: PageObject
    ):

        class_name = (
            PlaywrightPageGenerator
            .get_clean_page_name(
                page_object.page_name
            )
        )

        lines = []

        lines.append(
            "from base.base_page import BasePage"
        )

        lines.append("")

        lines.append(
            f"class {class_name}(BasePage):"
        )

        lines.append("")

        lines.append(
            "    def __init__(self, page):"
        )

        lines.append(
            "        super().__init__(page)"
        )

        lines.append("")

        valid_elements = []

        for element in page_object.elements:

            locator = (
                PlaywrightPageGenerator
                .get_locator(
                    element.locator_type,
                    element.locator_value
                )
            )

            if not locator:

                continue

            field_name = (
                PlaywrightPageGenerator
                .get_field_name(
                    element.element_name
                )
            )

            valid_elements.append(
                (
                    field_name,
                    element
                )
            )

            lines.append(
                f'        self.{field_name} = page.locator("{locator}")'
            )

        lines.append("")
             
        # -------------------------
        # ACTION METHODS
        # -------------------------

        for field_name, element in valid_elements:

            method_suffix = (
                PlaywrightPageGenerator
                .to_pascal_case(
                    field_name
                )
            )

            element_type = (
                element.element_type
                .lower()
            )

            # INPUT

            if element_type in [

                "input",
                "textarea"

            ]:

                lines.append(
                    f"    def enter_{field_name}(self, value):"
                )

                lines.append(
                    f"        self.{field_name}.wait_for()"
                )

                lines.append(
                    f"        self.{field_name}.fill(value)"
                )

                lines.append("")

            # BUTTON

            elif element_type == "button":

                lines.append(
                    f"    def click_{field_name}(self):"
                )

                lines.append(
                    f"        self.{field_name}.wait_for()"
                )

                lines.append(
                    f"        self.{field_name}.click()"
                )

                lines.append("")

            # DROPDOWN

            elif element_type == "dropdown":

                lines.append(
                    f"    def select_{field_name}(self, value):"
                )

                lines.append(
                    f"        self.{field_name}.wait_for()"
                )

                lines.append(
                    f"        self.{field_name}.select_option(label=value)"
                )

                lines.append("")

            # CHECKBOX

            elif element_type == "checkbox":

                lines.append(
                    f"    def check_{field_name}(self):"
                )

                lines.append(
                    f"        if not self.{field_name}.is_checked():"
                )

                lines.append(
                    f"        self.{field_name}.wait_for()"
                )

                lines.append(
                    f"            self.{field_name}.check()"
                )

                lines.append("")

            # RADIO

            elif element_type == "radio":

                lines.append(
                    f"    def select_{field_name}(self):"
                )

                lines.append(
                    f"        self.{field_name}.wait_for()"
                )

                lines.append(
                    f"        self.{field_name}.check()"
                )

                lines.append("") 

        # -------------------------
        # VISIBILITY METHODS
        # -------------------------

        for field_name, element in valid_elements:

            lines.append(
                f"    def is_{field_name}_visible(self):"
            )

            lines.append(
                f"        return self.{field_name}.is_visible()"
            )

            lines.append("")            

        return "\n".join(
            lines
        )

    @staticmethod
    def save(
        page_object: PageObject
    ):

        output_dir = Path(
            f"{OutputPath.get_root()}/pages"
        )

        output_dir.mkdir(
            parents=True,
            exist_ok=True
        )

        class_name = (
            PlaywrightPageGenerator
            .get_clean_page_name(
                page_object.page_name
            )
        )

        file_name = (
            PlaywrightPageGenerator
            .to_snake_case(
                class_name
            )
            + ".py"
        )

        python_code = (
            PlaywrightPageGenerator
            .generate(
                page_object
            )
        )

        file_path = (
            output_dir
            / file_name
        )

        with open(
            file_path,
            "w",
            encoding="utf-8"
        ) as file:

            file.write(
                python_code
            )

        GenerationManifest.add_page(
            file_name
        )

        return str(
            file_path
        )