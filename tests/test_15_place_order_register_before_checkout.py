import pytest
from pages.page_15_place_order_register_befor_checkout import PlaceOrderRegisterBeforeCheckout as PO_RegBeforeCheckuut
from config.config import Configurations
from time import sleep

@pytest.mark.usefixtures("init_driver")
class TestRegisterBeforeCheckout:

    def test_14_place_order_register_while_checkout(self):

        test_15 = PO_RegBeforeCheckuut(self.driver)

        test_15.launch(Configurations.BASE_URL)
        assert test_15.get_title() == "Automation Exercise"

        test_15.click_signup_login()

        test_15.enter_name_and_email("Sparsh Vardhan", "sparsh_7@demomail.com")
        test_15.click_signup_btn()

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
            "mobile_number": "8846720889"
        }

        sleep(1)
        test_15.fill_details_section_1("Mr", "tester@12345", "28", "2", "2009")
        sleep(1)
        test_15.select_checkboxes()
        sleep(1)
        test_15.fill_details_section_2(additional_data)
        sleep(1)
        test_15.click_create_account()
        assert test_15.get_account_created_text() == "ACCOUNT CREATED!"

        test_15.click_products_button()
        test_15.add_products_to_cart()
        test_15.click_on_cart()
        assert "/view_cart" in test_15.verify_cart_page_displayed()

        test_15.proceed_to_checkout()

        test_15.enter_description_and_place_order("Deliver it ASAP")
        test_15.enter_payment_details("new_user1", "CARD0011", "432", "12", "2045")
        test_15.pay_and_confirm_order()
        assert "Congratulations" in test_15.verify_success_message()

        test_15.delete_account()
        assert "ACCOUNT DELETED!" == test_15.verify_account_deleted()
        test_15.click_on_continue()
        print("Test Case 14 Passed")