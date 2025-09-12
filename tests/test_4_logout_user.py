import pytest
from pages.page_4_logout_user import LogoutUserPage
from config.config import Configurations
from time import sleep

@pytest.mark.usefixtures("init_driver")
class TestLogoutUser:

    def test_4_logout_user(self):

        test_4 = LogoutUserPage(self.driver)
        
        test_4.launch(Configurations.BASE_URL)
        assert test_4.get_title() == "Automation Exercise"

        test_4.click_signup_login()
        assert test_4.get_login_heading_text() == "Login to your account"

        test_4.enter_correct_credentials("vardhansparsh46@gmail.com", "tester@12345")
        test_4.click_login_button()
        assert test_4.get_logged_in_user_text() == "Logged in as Sparsh Vardhan"

        test_4.click_logout_button()
        assert "/login" in test_4.verify_logout()
        sleep(2)