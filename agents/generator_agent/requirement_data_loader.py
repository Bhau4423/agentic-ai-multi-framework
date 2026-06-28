import json


class RequirementDataLoader:

    @staticmethod
    def load():

        with open(
            "data/intermediate/requirement_analysis.json",
            "r",
            encoding="utf-8"
        ) as file:

            return json.load(file)

    @staticmethod
    def get_base_url():

        data = (
            RequirementDataLoader.load()
        )

        return data.get(
            "base_url",
            ""
        )