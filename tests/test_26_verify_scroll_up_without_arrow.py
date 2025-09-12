import pytest
from pages.page_26_verify_scroll_up_without_arrow import VerifyScrollUpWithoutArrow
from config.config import Configurations

@pytest.mark.usefixtures("init_driver")
class TestCheckoutAddress:

    def test_26_verify_scroll_up_without_arrow(self):
        test_26 = VerifyScrollUpWithoutArrow(self.driver)

        test_26.launch(Configurations.BASE_URL)
        assert "Automation Exercise" in test_26.get_title()

        test_26.scroll_down_to_bottom()
        assert "SUBSCRIPTION" == test_26.verify_subs_visible()

        test_26.scroll_up_to_top()
        assert "Full-Fledged practice website for Automation Engineers" == test_26.verify_scrolled_up()
        