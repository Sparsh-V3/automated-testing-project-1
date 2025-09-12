from pages.base_page import BasePage
from locators.locators import TestCase12Locators as TC12

class AddProductsInCart(BasePage):

    def __init__(self, driver, timeout=5):
        super().__init__(driver, timeout)
    
    def click_products_button(self):
        self.click_webelement_base(TC12.PRODUCT_PAGE)
    
    def add_first_product_to_cart(self):
        element = self.scroll_into_view(TC12.PRODUCT_1_ADD)
        element.click()

    def continue_shopping(self):
        self.click_webelement_base(TC12.CONTINUE_SHOPPING)
    
    def add_second_product_to_cart(self):
        element = self.scroll_into_view(TC12.PRODUCT_2_ADD)
        element.click()

    def click_view_cart(self):
        self.click_webelement_base(TC12.VIEW_CART)

    def verify_both_products_in_cart(self):
        self.elements_in_cart = self.find_webelements_base(TC12.TABLE_BODY_CONTENTS)
        return len(self.elements_in_cart)

    def verify_products_details_in_cart(self):
        cart_details = []
        for element in self.elements_in_cart:
            value_price = element.find_element(*TC12.PRICE).text
            value_quantity = element.find_element(*TC12.QUANTITY).text
            value_total = element.find_element(*TC12.TOTAL).text
            cart_details.append((value_price, value_quantity, value_total))
        return cart_details