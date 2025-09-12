import pytest
from pages.page_2_login_correct_credentials import LoginCorrectCredentials
from config.config import Configurations
from time import sleep

@pytest.mark.usefixtures("init_driver")
class TestLoginCorrectCredentials:

    def test_2_login_correct_credentials(self):
        test_2 = LoginCorrectCredentials(self.driver)
        
        test_2.launch(Configurations.BASE_URL)
        assert test_2.get_title() == "Automation Exercise"

        test_2.click_signup_login()
        assert test_2.get_login_heading_text() == "Login to your account"

        test_2.enter_correct_credentials("vardhansparsh46@gmail.com", "tester@12345")
        test_2.click_login_button()
        assert test_2.get_logged_in_user_text() == "Logged in as Sparsh Vardhan"
        sleep(2)


