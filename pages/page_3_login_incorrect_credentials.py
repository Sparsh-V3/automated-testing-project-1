from locators.locators import TestCase3Locators as TC3
from pages.base_page import BasePage

class LoginIncorrectCredentials(BasePage):

    def __init__(self, driver, timeout=10):
        super().__init__(driver, timeout)

    def click_signup_login(self):
        self.click_webelement_base(TC3.SIGNUP_LOGIN_LOCATOR)

    def get_login_heading_text(self):
        return self.find_webelement_base(TC3.LOGIN_HEADING_LOCATOR).text
    
    def enter_incorrect_credentials(self, email, password):
        self.enter_values(TC3.LOGIN_EMAIL_LOCATOR, email)
        self.enter_values(TC3.LOGIN_PASSWORD_LOCATOR, password)

    def click_login_button(self):
        self.click_webelement_base(TC3.LOGIN_BUTTON_LOCATOR)

    def get_error_text(self):
        return self.find_webelement_base(TC3.ERROR_CREDENTIALS_LOCATOR).text
