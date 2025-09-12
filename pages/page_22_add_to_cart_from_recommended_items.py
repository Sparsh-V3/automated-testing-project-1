from pages.base_page import BasePage
from locators.locators import TestCase22Locators as TC22

class AddToCartFromRecommendedItems(BasePage):

    def __init__(self, driver, timeout=10):
        super().__init__(driver, timeout)

    def scroll_to_recommended_items(self):
        return self.scroll_into_view(TC22.RECOMMENDED_ITEMS)

    def verify_recommended_items(self):
        return self.get_webelement_text(TC22.RECOMMENDED_ITEMS)

    def click_on_add_to_cart(self):
        self.click_webelement_base(TC22.RECOMMENDED_ITEM_TO_CART)

    def click_view_cart(self):
        self.click_webelement_base(TC22.VIEW_CART)
    
    def verify_that_product_in_cart_page(self):
        return len(self.find_webelements_base(TC22.CART_ITEM))