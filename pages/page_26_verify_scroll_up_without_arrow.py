from pages.base_page import BasePage
from locators.locators import TestCase25Locators as TC25

class VerifyScrollUpWithoutArrow(BasePage):

    def __init__(self, driver, timeout=5):
        super().__init__(driver, timeout)

    def scroll_down_to_bottom(self):
        self.scroll_to_bottom()
    
    def verify_subs_visible(self):
        return self.get_webelement_text(TC25.SUBSCRIPTION)
    
    def scroll_up_to_top(self):
        self.scroll_to_top()
    
    def verify_scrolled_up(self):
        return self.get_webelement_text(TC25.MAIN_SUB_TITLE)
    