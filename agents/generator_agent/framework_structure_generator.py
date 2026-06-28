from pathlib import Path

from agents.generator_agent.framework_selector import (
    FrameworkSelector
)


class FrameworkStructureGenerator:

    @staticmethod
    def create():

        framework = (
            FrameworkSelector.get_framework()
        )

        if framework == "java-selenium":

            root_folder = (
                "generated_framework/java_selenium"
            )

        elif framework == "python-playwright":

            root_folder = (
                "generated_framework/python_playwright"
            )

        else:

            raise ValueError(
                f"Unsupported framework: {framework}"
            )

        folders = [

            f"{root_folder}/base",

            f"{root_folder}/pages",

            f"{root_folder}/tests",

            f"{root_folder}/config",

            f"{root_folder}/utils",

            f"{root_folder}/data",

            f"{root_folder}/reports",

            f"{root_folder}/traceability"
        ]

        for folder in folders:

            Path(
                folder
            ).mkdir(
                parents=True,
                exist_ok=True
            )

        return folders