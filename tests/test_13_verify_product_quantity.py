import pytest
from pages.page_13_verify_product_quantity_in_cart import  VerifyProductQuantity
from config.config import Configurations
from time import sleep

@pytest.mark.usefixtures("init_driver")
class TestVerifyProductQuantity:

    def test_13_verify_product_quantity(self):

        test_13 = VerifyProductQuantity(self.driver)

        test_13.launch(Configurations.BASE_URL)
        assert test_13.get_title() == "Automation Exercise"
    
        test_13.click_products_button()
        test_13.click_view_product()
        assert "/product_details" in test_13.verify_product_detail_opened()

        test_13.increase_quantity_to_4()
        test_13.add_to_cart()
        test_13.click_view_cart()
        assert "4" == test_13.verify_product_with_exact_quantity()
        print("Test Case 13 Passed")