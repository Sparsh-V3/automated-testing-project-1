from pages.base_page import BasePage
from locators.locators import TestCase6Locators as TC6
from utils.file_handler_util import FileHandlerUtil

class ContactUsFormPage(BasePage):

    def __init__(self, driver, timeout=5):
        super().__init__(driver, timeout)

    def click_contact_us(self):
        self.click_webelement_base(TC6.CONTACT_US_LOCATOR)
    
    def verify_contact_us(self):
        return self.get_webelement_text(TC6.GET_IN_TOUCH_LOCATOR)        
    
    def enter_values_in_form(self, values):
        for ele_key, ele_value in TC6.FORM_ELEMENTS_LOCATOR.items():
            self.enter_values(ele_value, values[ele_key])
        
    def upload_file(self, filename="sample1.png"):
        self.enter_values(TC6.UPLOAD_FILE_LOCATOR, FileHandlerUtil.get_file_path(filename))
    