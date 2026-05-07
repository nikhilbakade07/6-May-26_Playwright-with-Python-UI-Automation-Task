import pytest
from pages.text_box_page import TextBoxPage
from pages.web_tables_page import WebTablesPage


def test_text_box(page):
    tb = TextBoxPage(page)
    tb.navigate(tb.URL)
    tb.submit_form("John Doe", "john@test.com", "123 Street", "456 Avenue")
    assert "John Doe" in tb.get_text(tb.OUTPUT_NAME)


def test_checkbox(page):
    page.goto("https://demoqa.com/checkbox")
    page.click("button[title='Expand all']")
    page.click("label[for='tree-node-desktop']")
    assert "desktop" in page.inner_text("#result").lower()


def test_radio_button(page):
    page.goto("https://demoqa.com/radio-button")
    page.click("label[for='yesRadio']")
    assert "Yes" in page.inner_text(".text-success")


def test_web_table(page):
    wt = WebTablesPage(page)
    wt.navigate(wt.URL)
    wt.add_employee("Alice", "Smith", "alice@test.com", "30", "50000", "IT")
    results = wt.search_and_verify("Alice")
    assert "Alice" in results


def test_buttons(page):
    page.goto("https://demoqa.com/buttons")
    page.dblclick("#doubleClickBtn")
    page.click("#rightClickBtn", button="right")
    page.click("xpath=//button[text()='Click Me']")

    assert "double click" in page.inner_text("#doubleClickMessage")
    assert "right click" in page.inner_text("#rightClickMessage")
    assert "dynamic click" in page.inner_text("#dynamicClickMessage")
