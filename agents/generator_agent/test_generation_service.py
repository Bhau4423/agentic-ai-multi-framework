from agents.generator_agent.semantic_element_mapper import (
    SemanticElementMapper
)

from agents.generator_agent.java_test_generator import (
    JavaTestGenerator
)

from agents.generator_agent.playwright_test_generator import (
    PlaywrightTestGenerator
)

from agents.generator_agent.framework_selector import (
    FrameworkSelector
)


class TestGenerationService:

    @staticmethod
    def generate_test(
        scenario: dict,
        page: dict
    ):

        semantic_mapper = (
            SemanticElementMapper()
        )

        semantic_mapping = (
            semantic_mapper.map_scenario(
                scenario,
                page
            )
        )

        # print(
        #     f"Semantic Confidence: "
        #     f"{semantic_mapping.confidence_score}"
        # )

        framework = (
            FrameworkSelector.get_framework()
        )

        if framework == "java-selenium":

            file_path = (
                JavaTestGenerator.save(
                    semantic_mapping
                )
            )

        elif framework == "python-playwright":

            file_path = (
                PlaywrightTestGenerator.save(
                    semantic_mapping
                )
            )

        else:

            raise ValueError(
                f"Unsupported Framework: {framework}"
            )

        return {

            "semantic_mapping":
                semantic_mapping,

            "file_path":
                file_path
        }