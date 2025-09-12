import pytest
from pages.page_24_download_invoice_after_purchase_order import DownloadInvoiceAfterPurchaseOrder
from config.config import Configurations
import os


@pytest.mark.usefixtures("init_driver")
class TestCheckoutAddress:

    def test_24_download_invoice_after_purchase_order(self):
        test_24 = DownloadInvoiceAfterPurchaseOrder(self.driver)

        test_24.launch(Configurations.BASE_URL)
        assert "Automation Exercise" in test_24.get_title()

        test_24.click_signup_login()
        test_24.enter_name_and_email(name="Test User",
            email="testinguser30@example.com",)
        test_24.fill_signup_form(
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
        assert "ACCOUNT CREATED!" in test_24.verify_account_created()
        test_24.click_continue_after_account()

        assert "Logged in as" in test_24.verify_logged_in_as()
        
        test_24.click_on_products()
        test_24.add_product_to_cart()
        test_24.view_cart()
        assert "Shopping Cart" in test_24.verify_cart_page()

        test_24.proceed_to_checkout()
        delivery_address = test_24.get_delivery_address()
        billing_address = test_24.get_billing_address()
        assert delivery_address == billing_address, "Delivery and billing addresses do not match!"

        test_24.enter_description_and_place_order("Deliver it ASAP")
        test_24.enter_payment_details("new_user1", "CARD0011", "432", "12", "2045")
        test_24.pay_and_confirm_order()
        assert "Congratulations" in test_24.verify_success_message()

        file_path = test_24.download_invoice_and_verify()
        assert os.path.exists(file_path), "Invoice file was not found in Downloads folder"
