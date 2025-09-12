from pages.base_page import BasePage
from locators.locators import TestCase20Locators as TC20
from time import sleep

class SearchProductsVerifyCartAfterLogin(BasePage):

    def __init__(self, driver, timeout=10):
        super().__init__(driver, timeout)

    def click_products_button(self):
        self.click_webelement_base(TC20.PRODUCTS_LOCATOR)
    
    def verify_products_page_navigation(self):
        return self.get_url()
    
    def enter_product_in_search_input_and_click(self, search):
        self.enter_values(TC20.SEARCH_INPUT, search)
        self.click_webelement_base(TC20.SEARCH_BTN)
    
    def verify_searched_products_visible(self):
        return self.get_webelement_text(TC20.SEARCHED_PRODUCTS_HEADING)

    def verify_all_searched_products_visible(self):
        return len(self.find_presence_of_webelements(TC20.SEARCHED_PRODUCTS))
    
    def add_searched_products_to_cart(self):
        for item in range(1, len(self.find_presence_of_webelements(TC20.SEARCHED_PRODUCTS))*2-1,2):
            self.mouse_hover_with_wait_for_test_20(TC20.specific_product_locator(item))
            self.click_webelement_base(TC20.CONTINUE_SHOPPING)
    
    def click_on_cart_and_verify_products(self):
        self.click_webelement_base(TC20.CART)
        return len(self.find_presence_of_webelements(TC20.CART_PRODUCTS))

    def click_on_signup_login(self):
        self.click_webelement_base(TC20.SIGNUP_LOGIN)
    
    def enter_login_details_and_submit(self, email, password):
        self.enter_values(TC20.LOGIN_EMAIL_LOCATOR, email)
        self.enter_values(TC20.LOGIN_PASSWORD_LOCATOR, password)
        self.click_webelement_base(TC20.LOGIN_BUTTON_LOCATOR)
    
    def remove_all_products_from_cart(self):
        sleep(1)
        for item in range(1,len(self.find_presence_of_webelements(TC20.CART_BODY))+1):
            self.scroll_into_view(TC20.remove_specific_product(item)).click()
    
    def verify_empty_cart(self):
        self.scroll_into_view(TC20.EMPTY_CART)
        return self.get_webelement_text(TC20.EMPTY_CART)
    
