from pathlib import Path

from agents.generator_agent.generation_manifest import (
    GenerationManifest
)

from agents.generator_agent.output_path import (
    OutputPath
)


class ReviewFileProvider:

    @staticmethod
    def get_generated_test_files():

        manifest = (
            GenerationManifest.load()
        )

        files = []

        test_folder = (
            Path(
                OutputPath.get_root()
            )
            / "tests"
        )

        for file_name in manifest.get(
            "generated_tests",
            []
        ):

            file_path = (
                test_folder
                / file_name
            )

            if file_path.exists():

                files.append(
                    file_path
                )

        return files

    @staticmethod
    def get_generated_page_files():

        manifest = (
            GenerationManifest.load()
        )

        files = []

        page_folder = (
            Path(
                OutputPath.get_root()
            )
            / "pages"
        )

        for file_name in manifest.get(
            "generated_pages",
            []
        ):

            file_path = (
                page_folder
                / file_name
            )

            if file_path.exists():

                files.append(
                    file_path
                )

        return files