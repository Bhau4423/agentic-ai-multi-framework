from agents.generator_agent.framework_selector import (
    FrameworkSelector
)


class WaitGenerator:

    @staticmethod
    def get_safe_element_name(
        element_name: str
    ):

        return (
            element_name
            .replace(" ", "_")
            .replace("-", "_")
            .replace("[", "_")
            .replace("]", "_")
            .lower()
        )

    @staticmethod
    def generate(
        action_type: str,
        element_name: str
    ):

        framework = (
            FrameworkSelector.get_framework()
        )

        element_name = (
            WaitGenerator.get_safe_element_name(
                element_name
            )
        )

        action_type = (
            action_type.upper()
        )

        # ======================================
        # JAVA SELENIUM
        # ======================================

        if framework == "java-selenium":

            if action_type == "CLICK":

                return (
                    f"wait.until("
                    f"ExpectedConditions."
                    f"elementToBeClickable("
                    f"page.get_{element_name}()"
                    f"));"
                )

            return (
                f"wait.until("
                f"ExpectedConditions."
                f"visibilityOf("
                f"page.get_{element_name}()"
                f"));"
            )

        # ======================================
        # PYTHON PLAYWRIGHT
        # ======================================

        return (
            'page.wait_for_load_state("networkidle")'
        )