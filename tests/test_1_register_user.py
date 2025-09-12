import pytest
from pages.page_1_register_user import RegisterUserPage
from config.config import Configurations
from time import sleep

@pytest.mark.usefixtures("init_driver")
class TestRegisterUser:

    def test_1_register_user(self):
        test_1 = RegisterUserPage(self.driver)
        
        test_1.launch(Configurations.BASE_URL)
        assert test_1.get_title() == "Automation Exercise"
        
        test_1.click_signup_login()
        assert test_1.get_signup_heading_text() == "New User Signup!"

        test_1.enter_name_and_email("Sparsh Vardhan", "vardhansparsh46@gmail.com")
        test_1.click_signup_btn()
        assert test_1.get_signup_acc_info_text() == "ENTER ACCOUNT INFORMATION"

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
        test_1.fill_details_section_1("Mr", "tester@12345", "28", "2", "2009")
        sleep(1)
        test_1.select_checkboxes()
        sleep(1)
        test_1.fill_details_section_2(additional_data)
        sleep(1)
        test_1.click_create_account()
        assert test_1.get_account_created_text() == "ACCOUNT CREATED!"
