import json
from pathlib import Path


class FrameworkSelector:
    """
    Reads the selected automation framework
    from project_config.json.
    """

    CONFIG_FILE = Path("config/project_config.json")

    DEFAULT_FRAMEWORK = "java-selenium"

    @classmethod
    def get_framework(cls) -> str:
        """
        Returns the selected framework.

        Default:
            java-selenium
        """

        try:

            with open(
                cls.CONFIG_FILE,
                "r",
                encoding="utf-8"
            ) as file:

                config = json.load(file)

            return config.get(
                "framework",
                cls.DEFAULT_FRAMEWORK
            )

        except Exception:

            return cls.DEFAULT_FRAMEWORK