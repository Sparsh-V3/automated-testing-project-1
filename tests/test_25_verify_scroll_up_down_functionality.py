import pytest
from pages.page_25_verify_scroll_up_down_functionality import VerifyScrollUpDownFunctionality as VerifyScrollFunctionality
from config.config import Configurations

@pytest.mark.usefixtures("init_driver")
class TestCheckoutAddress:

    def test_25_verify_scroll_up_down_functionality(self):
        test_25 = VerifyScrollFunctionality(self.driver)

        test_25.launch(Configurations.BASE_URL)
        assert "Automation Exercise" in test_25.get_title()

        test_25.scroll_down_to_bottom()
        assert "SUBSCRIPTION" == test_25.verify_subs_visible()

        test_25.click_arrow_up()
        assert "Full-Fledged practice website for Automation Engineers" == test_25.verify_scrolled_up()
    