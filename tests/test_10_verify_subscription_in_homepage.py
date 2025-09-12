import pytest
from pages.page_10_verify_subscription_in_homepage import VerifySubscriptionInHomePage
from config.config import Configurations
from time import sleep

@pytest.mark.usefixtures("init_driver")
class TestVerifySubscriptionInHomePage:

    def test_10_verify_subscription_in_homepage(self):

        test_10 = VerifySubscriptionInHomePage(self.driver)
        
        test_10.launch(Configurations.BASE_URL)
        assert test_10.get_title() == "Automation Exercise"

        test_10.scroll_to_footer()
        assert "SUBSCRIPTION" == test_10.verify_subscription()

        test_10.enter_email_and_click("vardhansparsh46@gmail.com")
        assert "You have been successfully subscribed!" == test_10.verify_subscribed()
        print("Test Case 10 Passed")