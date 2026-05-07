from .base_page import BasePage

class RadioButtonPage(BasePage):
    URL = "https://demoqa.com"
    YES_RADIO = "label[for='yesRadio']"
    SUCCESS_MESSAGE = ".text-success"

    def select_yes(self):
        self.navigate(self.URL)
        self.click(self.YES_RADIO)

    def get_success_text(self):
        return self.get_text(self.SUCCESS_MESSAGE)
