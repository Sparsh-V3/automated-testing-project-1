from pages.base_page import BasePage
from locators.locators import TestCase16Locators as TC16

class PlaceOrderLoginBeforeCheckout(BasePage):

    def __init__(self, driver, timeout=10):
        super().__init__(driver, timeout)
        self.tc16 = TC16()

    def click_signup_login(self):
        self.click_webelement_base(self.tc16.get_instance_ref_loc_2().SIGNUP_LOGIN_LOCATOR)
    
    def enter_correct_credentials(self, email, password):
        self.enter_values(self.tc16.get_instance_ref_loc_2().LOGIN_EMAIL_LOCATOR, email)
        self.enter_values(self.tc16.get_instance_ref_loc_2().LOGIN_PASSWORD_LOCATOR, password)

    def click_login_button(self):
        self.click_webelement_base(self.tc16.get_instance_ref_loc_2().LOGIN_BUTTON_LOCATOR)

    def get_logged_in_user_text(self):
        return self.get_webelement_text(self.tc16.get_instance_ref_loc_2().LOGGED_IN_USER_LOCATOR)
    
    def click_products_button(self):
        self.click_webelement_base(self.tc16.get_instance_ref_loc_14().PRODUCT_PAGE)
    
    def add_products_to_cart(self):
        for item in range(1,5):
            self.scroll_into_view(self.tc16.get_instance_ref_loc_14().specific_product_locator(item)).click()
            self.click_webelement_base(self.tc16.get_instance_ref_loc_14().CONTINUE_SHOPPING)
    
    def click_on_cart(self):
        self.click_webelement_base(self.tc16.get_instance_ref_loc_14().VIEW_CART)

    def verify_cart_page_displayed(self):
        return self.get_url()
    
    def proceed_to_checkout(self):
        self.click_webelement_base(self.tc16.get_instance_ref_loc_14().PROCEED_TO_CHECKOUT)
    
    def enter_description_and_place_order(self, comments):
        self.enter_values(self.tc16.get_instance_ref_loc_14().TEXTAREA, comments)
        self.click_webelement_base(self.tc16.get_instance_ref_loc_14().PLACE_ORDER)
    
    def enter_payment_details(self, name, card_no, cvc, expiry_month, expiry_year):
        self.enter_values(self.tc16.get_instance_ref_loc_14().NAME_ON_CARD, name)
        self.enter_values(self.tc16.get_instance_ref_loc_14().CARD_NUMBER, card_no)
        self.enter_values(self.tc16.get_instance_ref_loc_14().CVC, cvc)
        self.enter_values(self.tc16.get_instance_ref_loc_14().EXPIRY_MONTH, expiry_month)
        self.enter_values(self.tc16.get_instance_ref_loc_14().EXPIRY_YEAR, expiry_year)
    
    def pay_and_confirm_order(self):
        self.click_webelement_base(self.tc16.get_instance_ref_loc_14().PAY_BUTTON)
    
    def verify_success_message(self):
        return self.get_webelement_text(self.tc16.get_instance_ref_loc_14().CONGRATS_MESSAGE)
    