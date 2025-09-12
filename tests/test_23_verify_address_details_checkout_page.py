import pytest
from pages.page_23_verify_address_details_checkout_page import VerifyAddressCheckoutPage
from config.config import Configurations


@pytest.mark.usefixtures("init_driver")
class TestVerifyAddressDetailsCheckoutPage:

    def test_23_verify_address_details_checkout_page(self):
        test_23 = VerifyAddressCheckoutPage(self.driver)

        test_23.launch(Configurations.BASE_URL)
        assert "Automation Exercise" in test_23.get_title()

        test_23.click_signup_login()
        test_23.enter_name_and_email(name="Test User",
            email="testinguser15@example.com",)
        test_23.fill_signup_form(
            title="Mr",
            first_name="Testing",
            last_name="User",
            password="Password123",
            address1="123 Test Street",
            address2="abcxyz",
            country="India",
            state="TestState",
            city="TestCity",
            zipcode="12345",
            mobile="9999999999"
        )
        assert "ACCOUNT CREATED!" in test_23.verify_account_created()
        test_23.click_continue_after_account()

        assert "Logged in as" in test_23.verify_logged_in_as()
        
        test_23.click_on_products()
        test_23.add_product_to_cart()
        test_23.view_cart()
        assert "Shopping Cart" in test_23.verify_cart_page()

        test_23.proceed_to_checkout()
        delivery_address = test_23.get_delivery_address()
        billing_address = test_23.get_billing_address()
        assert delivery_address == billing_address, "Delivery and billing addresses do not match!"

        test_23.delete_account()
        assert "ACCOUNT DELETED!" in test_23.verify_account_deleted()
        test_23.continue_after_delete()
