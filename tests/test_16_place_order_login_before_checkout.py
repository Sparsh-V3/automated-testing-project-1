import pytest
from pages.page_16_place_order_login_before_checkout import PlaceOrderLoginBeforeCheckout as PO_LoginBeforeCheckuut
from config.config import Configurations
from time import sleep

@pytest.mark.usefixtures("init_driver")
class TestRegisterBeforeCheckout:

    def test_16_place_order_login_before_checkout(self):

        test_16 = PO_LoginBeforeCheckuut(self.driver)

        test_16.launch(Configurations.BASE_URL)
        assert test_16.get_title() == "Automation Exercise"

        test_16.click_signup_login()

        test_16.enter_correct_credentials("valid_email@address", "testinguser@12345")
        test_16.click_login_button()
        assert "Logged in as TestUser" == test_16.get_logged_in_user_text()

        test_16.click_products_button()
        test_16.add_products_to_cart()
        test_16.click_on_cart()
        assert "/view_cart" in test_16.verify_cart_page_displayed()

        test_16.proceed_to_checkout()

        # Verify Address Details and Review Your Order [On Hold]

        test_16.enter_description_and_place_order("Deliver it soon")

        test_16.enter_payment_details("new_user1", "CARD0011", "432", "12", "2045")
        test_16.pay_and_confirm_order()
        assert "Congratulations" in test_16.verify_success_message()
