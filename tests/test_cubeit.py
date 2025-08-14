from playwright.sync_api import Page, expect

BASE_URL = "http://127.0.0.1:8000/"

def test_cube(page: Page):
    page.goto(BASE_URL)

    input_field = page.get_by_placeholder("Enter a number")
    input_field.fill("5")

    cube_button = page.get_by_role("button", name = "Cube")
    cube_button.click()

    result = page.locator("div#result")

    expect(result).to_contain_text("125")

def test_empty_field(page: Page):
    page.goto(BASE_URL)

    input_field = page.get_by_placeholder("Enter a number")
    input_field.fill("")

    cube_button = page.get_by_role("button", name = "Cube")
    cube_button.click()

    result = page.locator("div#result")

    expect(result).to_have_text("Please enter a number!")