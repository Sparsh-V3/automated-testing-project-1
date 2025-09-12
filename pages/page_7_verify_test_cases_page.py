from pages.base_page import BasePage
from locators.locators import TestCase7Locators as TC7

class VerifyTestCasesPage(BasePage):

    def __init__(self, driver, timeout=5):
        super().__init__(driver, timeout)

    def click_on_test_cases(self):
        self.click_webelement_base(TC7.TEST_CASES_LOCATOR)
    
    def verify_test_cases_page(self):
        return self.driver.current_url