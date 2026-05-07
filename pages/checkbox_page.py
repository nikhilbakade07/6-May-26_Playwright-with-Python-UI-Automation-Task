from .base_page import BasePage

class CheckboxPage(BasePage):
    URL = "https://demoqa.com"
    EXPAND_ALL = "button[title='Expand all']"
    DESKTOP_CHECKBOX = "label[for='tree-node-desktop']"
    RESULT_TEXT = "#result"

    def expand_and_select_desktop(self):
        self.navigate(self.URL)
        self.click(self.EXPAND_ALL)
        self.click(self.DESKTOP_CHECKBOX)

    def get_selected_text(self):
        return self.get_text(self.RESULT_TEXT)

