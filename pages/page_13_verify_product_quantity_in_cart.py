from pages.base_page import BasePage
from locators.locators import TestCase13Locators as TC13

class VerifyProductQuantity(BasePage):

    def __init__(self, driver, timeout=5):
        super().__init__(driver, timeout)
    
    def click_products_button(self):
        self.click_webelement_base(TC13.PRODUCT_PAGE)

    def click_view_product(self):
        self.scroll_into_view(TC13.VIEW_PRODUCT).click()
        # self.click_webelement_base(TC13.VIEW_PRODUCT)

    def verify_product_detail_opened(self):
        return self.get_url()

    def increase_quantity_to_4(self):
        self.enter_values(TC13.INPUT_QUANTITY, 4)

    def add_to_cart(self):
        self.click_webelement_base(TC13.ADD_TO_CART)
    
    def click_view_cart(self):
        self.click_webelement_base(TC13.VIEW_CART)
    
    def verify_product_with_exact_quantity(self):
        return self.get_webelement_text(TC13.QUANTITY_BUTTON)
