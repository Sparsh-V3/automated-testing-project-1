import pytest
from pages.page_12_add_products_in_cart import  AddProductsInCart
from config.config import Configurations
from time import sleep

@pytest.mark.usefixtures("init_driver")
class TestAddProductsToCart:

    VERIFICATION_DATA = [("Rs. 500", "1", "Rs. 500"), ("Rs. 400", "1", "Rs. 400")]

    def test_12_add_products_in_cart(self):

        test_12 = AddProductsInCart(self.driver)
        
        test_12.launch(Configurations.BASE_URL)
        assert test_12.get_title() == "Automation Exercise"

        test_12.click_products_button()
        test_12.add_first_product_to_cart()
        test_12.continue_shopping()
        test_12.add_second_product_to_cart()
        test_12.click_view_cart()
        
        assert 2 == test_12.verify_both_products_in_cart()
        data = test_12.verify_products_details_in_cart()

        for index_value, specific_data in enumerate(data):
            assert TestAddProductsToCart.VERIFICATION_DATA[index_value] == specific_data
        print("Test Case 12 Passed")    