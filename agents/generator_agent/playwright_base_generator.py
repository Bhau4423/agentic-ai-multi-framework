from pathlib import Path

from agents.generator_agent.output_path import (
    OutputPath
)


class PlaywrightBaseGenerator:

    @staticmethod
    def generate():

        lines = []

        lines.append(
            "class BasePage:"
        )

        lines.append("")

        lines.append(
            "    def __init__(self, page):"
        )

        lines.append(
            "        self.page = page"
        )

        lines.append("")

        lines.append(
            "    def open(self, url):"
        )

        lines.append(
            "        self.page.goto(url)"
        )

        lines.append("")

        lines.append(
            "    def get_title(self):"
        )

        lines.append(
            "        return self.page.title()"
        )

        lines.append("")

        lines.append(
            "    def get_url(self):"
        )

        lines.append(
            "        return self.page.url"
        )

        return "\n".join(
            lines
        )

    @staticmethod
    def save():

        output_dir = Path(
            f"{OutputPath.get_root()}/base"
        )

        output_dir.mkdir(
            parents=True,
            exist_ok=True
        )

        file_path = (
            output_dir
            / "base_page.py"
        )

        with open(
            file_path,
            "w",
            encoding="utf-8"
        ) as file:

            file.write(
                PlaywrightBaseGenerator.generate()
            )

        return str(
            file_path
        )