import pytest
from pages.page_20_search_products_verify_cart_after_login import SearchProductsVerifyCartAfterLogin as SP_VerifyCartAfterLogin
from config.config import Configurations
from time import sleep

@pytest.mark.usefixtures("init_driver")
class TestSearchProductsVerifyCartAfterLogin:

    def test_20_search_products_verify_cart_after_login(self):

        test_20 = SP_VerifyCartAfterLogin(self.driver)

        test_20.launch(Configurations.BASE_URL)
        assert test_20.get_title() == "Automation Exercise"

        test_20.click_products_button()
        assert "/products" in test_20.verify_products_page_navigation()

        test_20.enter_product_in_search_input_and_click("Tshirt")
        assert "SEARCHED PRODUCTS" == test_20.verify_searched_products_visible()
        assert 0 != test_20.verify_all_searched_products_visible()

        test_20.add_searched_products_to_cart()
        assert 0 != test_20.click_on_cart_and_verify_products()

        test_20.click_on_signup_login()
        test_20.enter_login_details_and_submit("valid_email@address", "testinguser@12345")
        assert 0 != test_20.click_on_cart_and_verify_products()

        test_20.remove_all_products_from_cart()
        assert "Cart is empty!" in test_20.verify_empty_cart()
        print("Test Case 20 PASSED ✅")
