import pytest
from pages.page_19_view_and_cart_brand_products import ViewAndCartBrandProducts
from config.config import Configurations
from time import sleep

@pytest.mark.usefixtures("init_driver")
class TestViewAndCartBrandProducts:

    def test_19_view_and_cart_brand_products(self):

        test_19 = ViewAndCartBrandProducts(self.driver)

        test_19.launch(Configurations.BASE_URL)
        assert test_19.get_title() == "Automation Exercise"

        test_19.click_products_button()
        assert "BRANDS" == test_19.verify_brands_visible()

        test_19.click_on_any_brand()
        url, h_and_m = test_19.verify_that_brand()
        assert "H&M" in url
        assert 0 != h_and_m

        test_19.click_on_another_brand()
        url, polo = test_19.verify_that_brand()
        assert "Polo" in url
        assert 0 != polo
        print("Test Case 19 PASSED ✅")