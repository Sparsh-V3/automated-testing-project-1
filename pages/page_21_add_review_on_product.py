from pages.base_page import BasePage
from locators.locators import TestCase21Locators as TC21
from time import sleep

class AddReviewOnProduct(BasePage):

    def __init__(self, driver, timeout=10):
        super().__init__(driver, timeout)

    def click_products_button(self):
        self.click_webelement_base(TC21.PRODUCTS_LOCATOR)
    
    def verify_products_page_navigation(self):
        return self.get_url()

    def click_on_view_product(self):
        self.scroll_into_view(TC21.VIEW_PRODUCT).click()

    def scroll_to_review_section(self):
        return self.scroll_to_bottom()

    def verify_write_your_review_visible(self):
        return self.get_webelement_text(TC21.WRITE_REVIEW_HEADING)
    
    def enter_review_details(self, name, email, review):
        self.enter_values(TC21.NAME, name)
        self.enter_values(TC21.EMAIL, email)
        self.enter_values(TC21.REVIEW, review)

    def click_submit_review(self):
        self.click_webelement_base(TC21.SUBMIT_REVIEW)

    def verify_review_submission(self):
        return self.get_webelement_text(TC21.REVIEW_SUBMITTED)