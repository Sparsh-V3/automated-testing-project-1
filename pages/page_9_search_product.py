from pages.base_page import BasePage
from locators.locators import TestCase9Locators as TC9

class SearchProduct(BasePage):

    def __init__(self, driver, timeout=5):
        super().__init__(driver, timeout)
    
    def click_products(self):
        self.click_webelement_base(TC9.PRODUCTS_LOCATOR)
    
    def verify_all_products(self):
        return self.get_url()

    def enter_product_name(self, text):
        self.enter_values(TC9.SEARCH, text)
    
    def click_search(self):
        self.click_webelement_base(TC9.SEARCH_BTN)
    
    def verify_searched_products_heading(self):
        return self.get_webelement_text(TC9.SEARCHED_HEADING)
    
    def verify_all_related_searched_products(self):
        element =  self.find_webelement_base(TC9.SEARCHED_PRODUCT)
        return element.value_of_css_property("display")