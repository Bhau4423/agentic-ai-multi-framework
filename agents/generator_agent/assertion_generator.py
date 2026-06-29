from agents.generator_agent.framework_selector import (
    FrameworkSelector
)


class AssertionGenerator:

    @staticmethod
    def generate(
        scenario_title: str,
        scenario_type: str
    ):

        framework = (
            FrameworkSelector.get_framework()
        )

        title = scenario_title.lower()

        scenario_type = scenario_type.upper()

        # ==========================================
        # JAVA SELENIUM
        # ==========================================

        if framework == "java-selenium":

            if scenario_type == "POSITIVE":

                if (
                    "login" in title
                    or
                    "authentication" in title
                ):

                    return (
                        'Assert.assertTrue('
                        'driver.getCurrentUrl().contains("dashboard"));'
                    )

                if "search" in title:

                    return (
                        'Assert.assertTrue('
                        '!driver.getTitle().isEmpty());'
                    )

                if "contact" in title:

                    return (
                        'Assert.assertTrue('
                        '!driver.getPageSource().isEmpty());'
                    )

            elif scenario_type == "NEGATIVE":

                return (
                    'Assert.assertFalse('
                    'driver.getCurrentUrl().contains("dashboard"));'
                )

            elif scenario_type == "BOUNDARY":

                return (
                    'Assert.assertTrue('
                    'driver.getCurrentUrl().length() > 0);'
                )

            return (
                'Assert.assertTrue('
                'driver.getCurrentUrl().length() > 0);'
            )

        # ==========================================
        # PYTHON PLAYWRIGHT
        # ==========================================

        if scenario_type == "POSITIVE":

            return (
                "assert page.url is not None"
            )

        elif scenario_type == "NEGATIVE":

            return (
                "assert page.url is not None"
            )

        elif scenario_type == "BOUNDARY":

            return (
                "assert page.url is not None"
            )

        return (
            "assert page.url is not None"
        )