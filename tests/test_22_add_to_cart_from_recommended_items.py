import pytest
from pages.page_22_add_to_cart_from_recommended_items import AddToCartFromRecommendedItems as ATC_RecommendedItems
from config.config import Configurations

@pytest.mark.usefixtures("init_driver")
class TestATCRecommendedItems:

    def test_22_atc_recommended_items(self):
        
        test_22 = ATC_RecommendedItems(self.driver)

        test_22.launch(Configurations.BASE_URL)
        assert "Automation Exercise" == test_22.get_title()

        test_22.scroll_to_recommended_items()
        assert 'RECOMMENDED ITEMS' == test_22.verify_recommended_items()

        test_22.click_on_add_to_cart()
        test_22.click_view_cart()
        assert 0 != test_22.verify_that_product_in_cart_page()
        print("Test Case 22 PASSED ✅")
