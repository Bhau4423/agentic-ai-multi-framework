from models.page_object_model import (
    PageObject,
    PageElement
)

from agents.generator_agent.playwright_page_generator import (
    PlaywrightPageGenerator
)


page = PageObject(

    page_name="Login",

    page_url="/login",

    elements=[

        PageElement(
            element_name="username",
            element_type="input",
            locator_type="id",
            locator_value="username"
        ),

        PageElement(
            element_name="password",
            element_type="input",
            locator_type="id",
            locator_value="password"
        ),

        PageElement(
            element_name="login",
            element_type="button",
            locator_type="id",
            locator_value="login"
        )

    ]
)

file_path = (
    PlaywrightPageGenerator.save(
        page
    )
)

print()

print("Generated File:")

print(file_path)