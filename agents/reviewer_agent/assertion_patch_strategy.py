from models.scenario_context_model import (
    ScenarioContext
)

from agents.generator_agent.framework_selector import (
    FrameworkSelector
)


class AssertionPatchStrategy:

    @staticmethod
    def generate_assertion(
        context: ScenarioContext
    ):

        framework = (
            FrameworkSelector.get_framework()
        )

        scenario_type = (
            context.scenario_type.upper()
        )

        expected_result = (
            context.expected_result.lower()
        )

        # ---------------------------------
        # JAVA SELENIUM
        # ---------------------------------

        if framework == "java-selenium":

            # NEGATIVE SCENARIO

            if scenario_type == "NEGATIVE":

                return (
                    'Assert.assertFalse('
                    'driver.getCurrentUrl().isEmpty());'
                )

            # URL VALIDATION

            if (
                "url" in expected_result
                or
                "page" in expected_result
                or
                "navigate" in expected_result
            ):

                return (
                    'Assert.assertTrue('
                    'driver.getCurrentUrl().length() > 0);'
                )

            # TEXT / VISIBILITY VALIDATION

            if (
                "message" in expected_result
                or
                "display" in expected_result
                or
                "visible" in expected_result
            ):

                return (
                    'Assert.assertTrue('
                    'driver.getPageSource().length() > 0);'
                )

            # DEFAULT

            return (
                'Assert.assertTrue('
                '!driver.getCurrentUrl().isEmpty());'
            )

        # ---------------------------------
        # PYTHON PLAYWRIGHT
        # ---------------------------------

        elif framework == "python-playwright":

            # NEGATIVE SCENARIO

            if scenario_type == "NEGATIVE":

                return (
                    "assert page.url != ''"
                )

            # URL VALIDATION

            if (
                "url" in expected_result
                or
                "page" in expected_result
                or
                "navigate" in expected_result
            ):

                return (
                    "assert page.url != ''"
                )

            # TEXT / VISIBILITY VALIDATION

            if (
                "message" in expected_result
                or
                "display" in expected_result
                or
                "visible" in expected_result
            ):

                return (
                    "assert page.content() != ''"
                )

            # DEFAULT

            return (
                "assert page.url != ''"
            )

        # ---------------------------------
        # UNKNOWN FRAMEWORK
        # ---------------------------------

        raise ValueError(
            f"Unsupported framework: {framework}"
        )