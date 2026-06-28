from agents.generator_agent.framework_selector import (
    FrameworkSelector
)


class OutputPath:

    @staticmethod
    def get_root():

        framework = (
            FrameworkSelector.get_framework()
        )

        if framework == "java-selenium":

            return (
                "generated_framework/java_selenium"
            )

        elif framework == "python-playwright":

            return (
                "generated_framework/python_playwright"
            )

        raise ValueError(
            f"Unsupported framework: {framework}"
        )