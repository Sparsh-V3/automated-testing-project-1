from pages.base_page import BasePage
from locators.locators import TestCase5Locators as TC5

class RegisterUserExistingEmailPage(BasePage):

    def __init__(self, driver, timeout=5):
        super().__init__(driver, timeout)

    def click_signup_login(self):
        self.click_webelement_base(TC5.SIGNUP_LOGIN_LOCATOR)

    def get_signup_heading_text(self):
        return self.get_webelement_text(TC5.SIGNUP_HEADING_LOCATOR)

    def enter_name_and_email(self, name, email):
        self.enter_values(TC5.NAME_LOCATOR, name)
        self.enter_values(TC5.EMAIL_LOCATOR, email)

    def click_signup_btn(self):
        self.click_webelement_base(TC5.SIGNUP_BTN_LOCATOR)
    
    def verify_email_exists(self):
        return self.get_webelement_text(TC5.EMAIL_EXISTS_LOCATOR)