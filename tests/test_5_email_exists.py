import pytest
from pages.page_5_register_user_existing_email import RegisterUserExistingEmailPage
from config.config import Configurations
from time import sleep

@pytest.mark.usefixtures("init_driver")
class TestRegisterEmailExists:

    def test_5_register_email_exists(self):

        test_5 = RegisterUserExistingEmailPage(self.driver)
        
        test_5.launch(Configurations.BASE_URL)
        assert test_5.get_title() == "Automation Exercise"

        test_5.click_signup_login()
        assert test_5.get_signup_heading_text() == "New User Signup!"

        test_5.enter_name_and_email("Sparsh Vardhan", "vardhansparsh46@gmail.com")
        test_5.click_signup_btn()
        assert test_5.verify_email_exists() == "Email Address already exist!"
