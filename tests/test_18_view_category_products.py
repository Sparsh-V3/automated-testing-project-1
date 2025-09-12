import pytest
from pages.page_18_view_category_products import ViewCategoryProducts
from config.config import Configurations
from time import sleep

@pytest.mark.usefixtures("init_driver")
class TestViweCategoryProducts:

    def test_18_view_category_products(self):

        test_18 = ViewCategoryProducts(self.driver)

        test_18.launch(Configurations.BASE_URL)
        assert test_18.get_title() == "Automation Exercise"

        test_18.click_products_button()
        assert "CATEGORY" == test_18.verify_category_visible()

        test_18.click_women_category()
        test_18.click_women_sub_category()
        url, women_category_title = test_18.verify_category_page()
        assert "category_products" in url
        assert "WOMEN - DRESS PRODUCTS" == women_category_title

        test_18.click_men_category()
        test_18.click_men_sub_category()
        url, women_category_title = test_18.verify_category_page()
        assert "MEN - TSHIRTS PRODUCTS" == test_18.verify_category_page()
        print("Test Case 18 PASSED ✅")