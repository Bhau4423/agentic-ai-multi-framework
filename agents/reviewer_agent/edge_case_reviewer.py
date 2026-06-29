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


class EdgeCaseReviewer:

    @staticmethod
    def load_boundary_scenarios():

        requirement_file = Path(
            "data/intermediate/requirement_analysis.json"
        )

        if not requirement_file.exists():

            return []

        with open(
            requirement_file,
            "r",
            encoding="utf-8"
        ) as file:

            data = json.load(
                file
            )

        return data.get(
            "boundary_scenarios",
            []
        )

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

        boundary_scenarios = (
            EdgeCaseReviewer.load_boundary_scenarios()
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

        for scenario in boundary_scenarios:

            expected_test = (
                EdgeCaseReviewer.create_expected_test_name(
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
                        f"EDGE-{finding_counter:03}",

                        severity=
                        "HIGH",

                        category=
                        "EDGE_CASE_NOT_COVERED",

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
                            "Boundary scenario is missing "
                            "its generated test script."
                        ),

                        recommendation=
                        (
                            "Regenerate the missing "
                            "boundary test script."
                        ),

                        impacted_component=
                        "Boundary Test Generation",

                        auto_fixable=
                        True
                    )
                )

                finding_counter += 1

        return findings