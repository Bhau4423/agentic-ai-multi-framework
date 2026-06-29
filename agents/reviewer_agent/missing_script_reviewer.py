import json
from pathlib import Path

from models.review_finding_model import (
    ReviewFinding
)

from agents.reviewer_agent.review_file_provider import (
    ReviewFileProvider
)

from agents.generator_agent.framework_selector import (
    FrameworkSelector
)

from agents.generator_agent.playwright_page_generator import (
    PlaywrightPageGenerator
)


class MissingScriptReviewer:

    @staticmethod
    def load_scenarios():

        file_path = Path(
            "data/intermediate/requirement_analysis.json"
        )

        if not file_path.exists():

            return []

        with open(
            file_path,
            "r",
            encoding="utf-8"
        ) as file:

            data = json.load(
                file
            )

        scenarios = []

        scenario_groups = [

            "positive_scenarios",
            "negative_scenarios",
            "boundary_scenarios"
        ]

        for group in scenario_groups:

            scenarios.extend(
                data.get(
                    group,
                    []
                )
            )

        return scenarios

    @staticmethod
    def create_expected_test_name(
        scenario_title: str
    ):

        words = (
            scenario_title
            .replace("-", " ")
            .replace("_", " ")
            .split()
        )

        class_name = ""

        for word in words:

            class_name += (
                word.capitalize()
            )

        framework = (
            FrameworkSelector.get_framework()
        )

        # -------------------------
        # JAVA SELENIUM
        # -------------------------

        if framework == "java-selenium":

            return (
                class_name
                + "Test.java"
            )

        # -------------------------
        # PYTHON PLAYWRIGHT
        # -------------------------

        class_name += "Test"

        return (
            PlaywrightPageGenerator.to_snake_case(
                class_name
            )
            + ".py"
        )

    @staticmethod
    def review():

        findings = []

        scenarios = (
            MissingScriptReviewer.load_scenarios()
        )

        generated_files = (
            ReviewFileProvider
            .get_generated_test_files()
        )

        generated_tests = {

            file.name

            for file in generated_files
        }

        finding_counter = 1

        for scenario in scenarios:

            expected_file = (
                MissingScriptReviewer.create_expected_test_name(
                    scenario.get(
                        "title",
                        ""
                    )
                )
            )

            if (
                expected_file
                not in generated_tests
            ):

                findings.append(

                    ReviewFinding(

                        finding_id=
                        f"SCR-{finding_counter:03}",

                        severity=
                        "HIGH",

                        category=
                        "MISSING_TEST_SCRIPT",

                        file_name=
                        expected_file,

                        scenario_id=
                        scenario.get(
                            "id"
                        ),

                        requirement_id=
                        scenario.get(
                            "requirement_id"
                        ),

                        description=
                        (
                            "Expected generated test script "
                            "is missing."
                        ),

                        recommendation=
                        (
                            "Regenerate the missing "
                            "test script."
                        ),

                        impacted_component=
                        "Test Generation",

                        auto_fixable=
                        True
                    )
                )

                finding_counter += 1

        return findings