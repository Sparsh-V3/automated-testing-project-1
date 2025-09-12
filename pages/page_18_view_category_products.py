from pages.base_page import BasePage
from locators.locators import TestCase18Locators as TC18

class ViewCategoryProducts(BasePage):

    def __init__(self, driver, timeout=10):
        super().__init__(driver, timeout)
    
    def click_products_button(self):
        self.click_webelement_base(TC18.PRODUCTS_LOCATOR)

    def verify_category_visible(self):
        return self.get_webelement_text(TC18.CATEGORY)

    def click_women_category(self):
        self.click_webelement_base(TC18.CATEGORY_WOMEN)
    
    def click_women_sub_category(self):
        self.click_webelement_base(TC18.WOMEN_SUB_CATEGORY_DRESS)

    def verify_category_page(self):
        return self.get_url(), self.get_webelement_text(TC18.CATEGORY_TITLE)

    def click_men_category(self):
        self.click_webelement_base(TC18.CATEGORY_MEN)
    
    def click_men_sub_category(self):
        self.click_webelement_base(TC18.MEN_SUB_CATEGORY_TSHIRT)

    