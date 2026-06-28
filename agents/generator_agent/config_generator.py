
from pathlib import Path

from agents.generator_agent.output_path import (
    OutputPath
)

from agents.generator_agent.requirement_data_loader import (
    RequirementDataLoader
)

class ConfigGenerator:

    @staticmethod
    def generate():

        lines = []

        base_url = (
            RequirementDataLoader.get_base_url()
        )

        lines.append(
            "browser=chrome"
        )

        lines.append("")

        lines.append(
            f"baseUrl={base_url}"
        ) 

        lines.append("")

        lines.append(
            "timeout=10"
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
            output_dir
            / "config.properties"
        )

        with open(
            file_path,
            "w",
            encoding="utf-8"
        ) as file:

            file.write(
                ConfigGenerator.generate()
            )

        return str(file_path)