from .base_page import BasePage


class ButtonsPage(BasePage):
    URL = "https://demoqa.com"
    DOUBLE_CLICK_BTN = "#doubleClickBtn"
    RIGHT_CLICK_BTN = "#rightClickBtn"
    # Using XPath for the dynamic button as its ID can be inconsistent
    DYNAMIC_CLICK_BTN = "//button[text()='Click Me']"

    DOUBLE_MSG = "#doubleClickMessage"
    RIGHT_MSG = "#rightClickMessage"
    DYNAMIC_MSG = "#dynamicClickMessage"

    def perform_actions(self):
        self.navigate(self.URL)
        # Double Click
        self.page.dblclick(self.DOUBLE_CLICK_BTN)
        # Right Click
        self.page.click(self.RIGHT_CLICK_BTN, button="right")
        # Dynamic Click
        self.click(self.DYNAMIC_CLICK_BTN)
