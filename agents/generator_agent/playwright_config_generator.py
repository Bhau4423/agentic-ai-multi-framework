from pathlib import Path

from agents.generator_agent.output_path import (
    OutputPath
)

from agents.generator_agent.requirement_data_loader import (
    RequirementDataLoader
)


class PlaywrightConfigGenerator:

    @staticmethod
    def generate():

        base_url = (
            RequirementDataLoader.get_base_url()
        )

        lines = []

        lines.append(
            f'BASE_URL = "{base_url}"'
        )

        lines.append("")

        lines.append(
            'BROWSER = "chromium"'
        )

        lines.append("")

        lines.append(
            "HEADLESS = False"
        )

        lines.append("")

        lines.append(
            "TIMEOUT = 10000"
        )

        return "\n".join(lines)

    @staticmethod
    def save():

        output_dir = Path(
            f"{OutputPath.get_root()}/config"
        )

        output_dir.mkdir(
            parents=True,
            exist_ok=True
        )

        file_path = (
            output_dir / "config.py"
        )

        with open(
            file_path,
            "w",
            encoding="utf-8"
        ) as file:

            file.write(
                PlaywrightConfigGenerator.generate()
            )

        return str(file_path)