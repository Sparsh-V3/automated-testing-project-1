from pages.base_page import BasePage
from locators.locators import TestCase11Locators as TC11

class VerifySubscriptionInCartPage(BasePage):

    def __init__(self, driver, timeout=5):
        super().__init__(driver, timeout)
    
    def click_on_cart(self):
        self.click_webelement_base(TC11.CART_PAGE)

    def scroll_to_footer(self):
        self.scroll_to_bottom()
    
    def verify_subscription(self):
        return self.get_webelement_text(TC11.SUBSCRIPTION_TEXT)

    def enter_email_and_click(self, email):
        self.enter_values(TC11.EMAIL_INPUT, email)
        self.click_webelement_base(TC11.ARROW_BTN)
    
    def verify_subscribed(self):
        return self.get_webelement_text(TC11.SUBSCRIPTION_ALERT)