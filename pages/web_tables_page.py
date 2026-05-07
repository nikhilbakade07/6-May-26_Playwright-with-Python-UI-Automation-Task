from .base_page import BasePage

class WebTablesPage(BasePage):
    URL = "https://demoqa.com/webtables"
    ADD_BTN = "#addNewRecordButton"
    SEARCH_BOX = "#searchBox"

    def add_employee(self, first, last, email, age, salary, dept):
        self.click(self.ADD_BTN)
        self.fill("#firstName", first)
        self.fill("#lastName", last)
        self.fill("#userEmail", email)
        self.fill("#age", age)
        self.fill("#salary", salary)
        self.fill("#department", dept)
        self.click("#submit")

    def search_and_verify(self, name):
        self.fill(self.SEARCH_BOX, name)
        return self.page.locator(".rt-tbody").inner_text()
