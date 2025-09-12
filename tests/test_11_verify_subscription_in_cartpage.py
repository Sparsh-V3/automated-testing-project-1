import pytest
from pages.page_11_verify_subscription_in_cartpage import  VerifySubscriptionInCartPage
from config.config import Configurations
from time import sleep

@pytest.mark.usefixtures("init_driver")
class TestVerifySubscriptionInCartPage:

    def test_11_verify_subscription_in_cartpage(self):

        test_11 = VerifySubscriptionInCartPage(self.driver)
        
        test_11.launch(Configurations.BASE_URL)
        assert test_11.get_title() == "Automation Exercise"

        test_11.click_on_cart()

        test_11.scroll_to_footer()
        assert "SUBSCRIPTION" == test_11.verify_subscription()

        test_11.enter_email_and_click("vardhansparsh46@gmail.com")
        assert "You have been successfully subscribed!" == test_11.verify_subscribed()
        print("Test Case 11 Passed")