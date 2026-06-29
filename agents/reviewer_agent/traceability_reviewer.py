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

from agents.generator_agent.java_test_generator import (
    JavaTestGenerator
)

from agents.generator_agent.playwright_test_generator import (
    PlaywrightTestGenerator
)

from agents.generator_agent.playwright_page_generator import (
    PlaywrightPageGenerator
)


class TraceabilityReviewer:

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

        scenarios.extend(
            data.get(
                "positive_scenarios",
                []
            )
        )

        scenarios.extend(
            data.get(
                "negative_scenarios",
                []
            )
        )

        scenarios.extend(
            data.get(
                "boundary_scenarios",
                []
            )
        )

        return scenarios

    @staticmethod
    def create_expected_test_name(
        scenario_title: str
    ):

        framework = (
            FrameworkSelector.get_framework()
        )

        # -------------------------
        # JAVA SELENIUM
        # -------------------------

        if framework == "java-selenium":

            return (
                JavaTestGenerator.create_class_name(
                    scenario_title
                )
                + ".java"
            )

        # -------------------------
        # PYTHON PLAYWRIGHT
        # -------------------------

        class_name = (
            PlaywrightTestGenerator.create_class_name(
                scenario_title
            )
        )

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
            TraceabilityReviewer.load_scenarios()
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

        # ---------------------------------
        # Requirement -> Scenario -> Test
        # ---------------------------------

        for scenario in scenarios:

            expected_test = (
                TraceabilityReviewer
                .create_expected_test_name(
                    scenario.get(
                        "title",
                        ""
                    )
                )
            )

            if (
                expected_test
                not in generated_tests
            ):

                findings.append(

                    ReviewFinding(

                        finding_id=
                        f"TRC-{finding_counter:03}",

                        severity=
                        "CRITICAL",

                        category=
                        "REQUIREMENT_TRACEABILITY",

                        file_name=
                        expected_test,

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
                            "Requirement scenario "
                            "is not covered by a "
                            "generated test."
                        ),

                        recommendation=
                        (
                            "Generate the missing "
                            "test script."
                        ),

                        impacted_component=
                        "Traceability",

                        auto_fixable=
                        True
                    )
                )

                finding_counter += 1

        return findings