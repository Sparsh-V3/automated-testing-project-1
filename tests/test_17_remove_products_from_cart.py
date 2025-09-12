import pytest
from pages.page_17_remove_products_from_cart import RemoveProductsFromCart
from config.config import Configurations
from time import sleep

@pytest.mark.usefixtures("init_driver")
class TestRemoveProductsFromCart:

    def test_17_remove_products_from_cart(self):

        test_17 = RemoveProductsFromCart(self.driver)

        test_17.launch(Configurations.BASE_URL)
        assert test_17.get_title() == "Automation Exercise"

        test_17.click_products_button()
        test_17.add_products_to_cart()
        test_17.click_on_cart()
        assert "/view_cart" in test_17.verify_cart_page_displayed()

        test_17.remove_products_from_cart()
        assert "Cart is empty!" in test_17.verify_empty_cart()
        print("Test Case 17 PASSED ✅")