from pages.base_page import BasePage
from locators.locators import TestCase19Locators as TC19

class ViewAndCartBrandProducts(BasePage):

    def __init__(self, driver, timeout=10):
        super().__init__(driver, timeout)

    def click_products_button(self):
        self.click_webelement_base(TC19.PRODUCTS_LOCATOR)

    def verify_brands_visible(self):
        return self.get_webelement_text(TC19.BRANDS)

    def click_on_any_brand(self):
        self.scroll_into_view(TC19.BRAND_H_and_M).click()
    
    def verify_that_brand(self):
        return self.get_url(), len(self.find_webelements_with_wait_presence(TC19.BRAND_PRODUCTS))
    
    def click_on_another_brand(self):
        self.scroll_into_view(TC19.BRAND_POLO).click()

    