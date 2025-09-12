from pages.base_page import BasePage
from locators.locators import TestCase10Locators as TC10

class VerifySubscriptionInHomePage(BasePage):

    def __init__(self, driver, timeout=5):
        super().__init__(driver, timeout)
    
    def scroll_to_footer(self):
        self.scroll_to_bottom()
    
    def verify_subscription(self):
        return self.get_webelement_text(TC10.SUBSCRIPTION_TEXT)

    def enter_email_and_click(self, email):
        self.enter_values(TC10.EMAIL_INPUT, email)
        self.click_webelement_base(TC10.ARROW_BTN)
    
    def verify_subscribed(self):
        return self.get_webelement_text(TC10.SUBSCRIPTION_ALERT)