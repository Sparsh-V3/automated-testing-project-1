from pages.base_page import BasePage
from locators.locators import TestCase25Locators as TC25

class VerifyScrollUpDownFunctionality(BasePage):

    def __init__(self, driver, timeout=5):
        super().__init__(driver, timeout)

    def scroll_down_to_bottom(self):
        self.scroll_to_bottom()
    
    def verify_subs_visible(self):
        return self.get_webelement_text(TC25.SUBSCRIPTION)
    
    def click_arrow_up(self):
        self.click_webelement_base(TC25.ARROW_UP)
    
    def verify_scrolled_up(self):
        return self.get_webelement_text(TC25.MAIN_SUB_TITLE)
    