from pages.base_page import BasePage
from locators.locators import TestCase4Locators as TC4

class LogoutUserPage(BasePage):

    def __init__(self, driver, timeout=5):
        super().__init__(driver, timeout)

    def click_signup_login(self):
        self.click_webelement_base(TC4.SIGNUP_LOGIN_LOCATOR)

    def get_login_heading_text(self):
        return self.get_webelement_text(TC4.LOGIN_HEADING_LOCATOR)
    
    def enter_correct_credentials(self, email, password):
        self.enter_values(TC4.LOGIN_EMAIL_LOCATOR, email)
        self.enter_values(TC4.LOGIN_PASSWORD_LOCATOR, password)

    def click_login_button(self):
        self.click_webelement_base(TC4.LOGIN_BUTTON_LOCATOR)

    def get_logged_in_user_text(self):
        return self.get_webelement_text(TC4.LOGGED_IN_USER_LOCATOR)

    def click_logout_button(self):
        self.click_webelement_base(TC4.LOGOUT_LOCATOR)
    
    def verify_logout(self):
        return self.driver.current_url
        