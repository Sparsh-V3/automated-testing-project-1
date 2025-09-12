import pytest
from pages.page_14_place_order_register_while_checkout import PlaceOrderRegisterWhileCheckout as PO_RegWhileCheckout
from config.config import Configurations
from time import sleep

@pytest.mark.usefixtures("init_driver")
class TestRegisterWhileCheckout:

    def test_14_place_order_register_while_checkout(self):

        test_14 = PO_RegWhileCheckout(self.driver)

        test_14.launch(Configurations.BASE_URL)
        assert test_14.get_title() == "Automation Exercise"
    
        test_14.click_products_button()
        test_14.add_products_to_cart()
        test_14.click_on_cart()
        assert "/view_cart" in test_14.verify_cart_page_displayed()

        test_14.proceed_to_checkout()
        test_14.register_and_login()

        test_14.enter_name_and_email("Sparsh Vardhan", "sparsh_7@demomail.com")
        test_14.click_signup_btn()

        additional_data = {
            "first_name": "Sparsh",
            "last_name": "Vardhan",
            "company": "Wipro",
            "address1": "Macchi Talab, Dockyard Lake",
            "address2": "Near Bronze Corner",
            "country": "India",
            "state": "Delhi",
            "city": "New Delhi",
            "zipcode": "120321",
            "mobile_number": "8846723927"
        }

        sleep(1)
        test_14.fill_details_section_1("Mr", "testinguser@12345", "28", "2", "2009")
        sleep(1)
        test_14.select_checkboxes()
        sleep(1)
        test_14.fill_details_section_2(additional_data)
        sleep(1)
        test_14.click_create_account()
        assert "ACCOUNT CREATED!" == test_14.get_account_created_text()

        test_14.click_on_continue()
        assert "Logged in as Sparsh Vardhan" == test_14.get_logged_in_user_text()

        test_14.click_on_cart()
        test_14.proceed_to_checkout()

        test_14.enter_description_and_place_order("Deliver it ASAP")
        test_14.enter_payment_details("new_user1", "CARD0011", "432", "12", "2045")
        test_14.pay_and_confirm_order()
        assert "Congratulations" in test_14.verify_success_message()

        test_14.delete_account()
        assert "ACCOUNT DELETED!" == test_14.verify_account_deleted()
        test_14.click_on_continue()
        print("Test Case 14 Passed")