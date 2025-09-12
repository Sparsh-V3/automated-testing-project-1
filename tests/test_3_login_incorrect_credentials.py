import pytest
from pages.page_3_login_incorrect_credentials import LoginIncorrectCredentials
from config.config import Configurations
from time import sleep

@pytest.mark.usefixtures("init_driver")
class TestLoginCorrectCredentials:

    def test_3_login_incorrect_credentials(self):

        test_3 = LoginIncorrectCredentials(self.driver)
        
        test_3.launch(Configurations.BASE_URL)
        assert test_3.get_title() == "Automation Exercise"

        test_3.click_signup_login()
        assert test_3.get_login_heading_text() == "Login to your account"

        test_3.enter_incorrect_credentials("vardhansparsh46@gmail.com", "testing@12345")
        test_3.click_login_button()
        assert test_3.get_error_text() == "Your email or password is incorrect!"
        sleep(2)