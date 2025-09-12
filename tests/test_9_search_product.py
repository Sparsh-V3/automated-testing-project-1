import pytest
from pages.page_9_search_product import SearchProduct
from config.config import Configurations
from time import sleep

@pytest.mark.usefixtures("init_driver")
class TestVerifyTestCasesPage:

    def test_9_search_product(self):

        test_9 = SearchProduct(self.driver)
        
        test_9.launch(Configurations.BASE_URL)
        assert test_9.get_title() == "Automation Exercise"

        test_9.click_products()
        test_9.verify_all_products()

        test_9.enter_product_name("TShirt")
        test_9.click_search()

        test_9.verify_searched_products_heading()
        assert "none" not in test_9.verify_all_related_searched_products()
