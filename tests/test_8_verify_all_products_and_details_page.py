import pytest
from pages.page_8_verify_all_products_and_details_page import VerifyAllProductsAndDetailsPage
from config.config import Configurations
from time import sleep

@pytest.mark.usefixtures("init_driver")
class TestVerifyTestCasesPage:

    PRODUCT_1_SUMMARY_TESTING = {
        "name": "Blue Top",
        "category": "Women", 
        "price": "500",
        "availability": "In Stock",
        "condition": "New",
        "brand": "Polo" 
    }

    def test_8_verify_all_products_and_details_page(self):

        test_8 = VerifyAllProductsAndDetailsPage(self.driver)
        
        test_8.launch(Configurations.BASE_URL)
        assert test_8.get_title() == "Automation Exercise"

        test_8.click_products()
        test_8.verify_all_products()

        test_8.click_first_product()
        result = test_8.verify_details()

        for key in self.PRODUCT_1_SUMMARY_TESTING:
            assert key in result, f"{key} not found in product summary"

        print("Test Case Passed")