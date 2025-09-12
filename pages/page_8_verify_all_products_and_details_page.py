from pages.base_page import BasePage
from locators.locators import TestCase8Locators as TC8
from selenium.common.exceptions import NoSuchElementException

class VerifyAllProductsAndDetailsPage(BasePage):

    def __init__(self, driver, timeout=5):
        super().__init__(driver, timeout)
    
    def click_products(self):
        self.click_webelement_base(TC8.PRODUCTS_LOCATOR)
    
    def verify_all_products(self):
        return self.get_url()

    def click_first_product(self):
        self.scroll_into_view(TC8.PRODUCT_1_DETAILS_LOCATOR).click()
    
    def verify_details(self):
        product_summary = []
        for data_key, locator in TC8.PRODUCT_1_SUMMARY.items():
            element = self.find_webelement_base(locator)
            if element:
                product_summary.append(data_key)
            else:
                raise NoSuchElementException(
                    f"Element for '{data_key}' not found using locator: {locator}"
                )
        print(product_summary)
        return product_summary