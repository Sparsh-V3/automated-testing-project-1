import pytest
from pages.page_21_add_review_on_product import AddReviewOnProduct
from config.config import Configurations
from time import sleep

@pytest.mark.usefixtures("init_driver")
class TestAddReviewOnProduct:

    def test_21_add_review_on_product(self):

        test_21 = AddReviewOnProduct(self.driver)

        test_21.launch(Configurations.BASE_URL)
        assert test_21.get_title() == "Automation Exercise"

        test_21.click_products_button()
        assert "/products" in test_21.verify_products_page_navigation()

        test_21.click_on_view_product()
        test_21.scroll_to_review_section()
        assert "WRITE YOUR REVIEW" == test_21.verify_write_your_review_visible()

        test_21.enter_review_details("Sparsh Vardhan", "vardhansparsh46@gmail.com", "It is kinda Okayish")
        test_21.click_submit_review()
        assert "Thank you for your review." == test_21.verify_review_submission()
        print("Test Case 21 PASSED ✅")
