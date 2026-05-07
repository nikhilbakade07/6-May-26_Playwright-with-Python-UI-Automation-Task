from .base_page import BasePage

class TextBoxPage(BasePage):
    URL = "https://demoqa.com/text-box"
    NAME_INPUT = "#userName"
    EMAIL_INPUT = "#userEmail"
    CURRENT_ADDR = "#currentAddress"
    PERM_ADDR = "#permanentAddress"
    SUBMIT_BTN = "#submit"
    OUTPUT_NAME = "#name"

    def submit_form(self, name, email, c_addr, p_addr):
        self.fill(self.NAME_INPUT, name)
        self.fill(self.EMAIL_INPUT, email)
        self.fill(self.CURRENT_ADDR, c_addr)
        self.fill(self.PERM_ADDR, p_addr)
        self.click(self.SUBMIT_BTN)
