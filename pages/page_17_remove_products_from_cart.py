from pages.base_page import BasePage
from locators.locators import TestCase17Locators as TC17

class RemoveProductsFromCart(BasePage):

    def __init__(self, driver, timeout=10):
        super().__init__(driver, timeout)
        self.tc17 = TC17()
    
    def click_products_button(self):
        self.click_webelement_base(self.tc17.get_instance_ref_loc_14().PRODUCT_PAGE)
    
    def add_products_to_cart(self):
        for item in range(1,5):
            self.scroll_into_view(self.tc17.get_instance_ref_loc_14().specific_product_locator(item)).click()
            self.click_webelement_base(self.tc17.get_instance_ref_loc_14().CONTINUE_SHOPPING)
    
    def click_on_cart(self):
        self.click_webelement_base(self.tc17.get_instance_ref_loc_14().VIEW_CART)

    def verify_cart_page_displayed(self):
        return self.get_url()

    def remove_products_from_cart(self):
        for item in range(1,5):
            self.scroll_into_view(TC17.specific_product_locator(item)).click()
    
    def verify_empty_cart(self):
        return self.get_webelement_text(TC17.EMPTY_CART)
