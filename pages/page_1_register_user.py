from pages.base_page import BasePage
from locators.locators import TestCase1Locators as TC1
from selenium.webdriver.support.select import Select

class RegisterUserPage(BasePage):

    def __init__(self, driver, timeout=10):
        super().__init__(driver, timeout)

    def click_signup_login(self):
        self.click_webelement_base(TC1.SIGNUP_LOGIN)

    def get_signup_heading_text(self):
        return self.get_webelement_text(TC1.SIGNUP_HEADING)

    def enter_name_and_email(self, name, email):
        self.enter_values(TC1.NAME, name)
        self.enter_values(TC1.EMAIL, email)

    def click_signup_btn(self):
        self.click_webelement_base(TC1.SIGNUP_BTN)

    def fill_details_section_1(self, title, password, day, month, year):
        if title.lower() == "mr":
            self.click_webelement_base(TC1.MR_TITLE)
        elif title.lower() == "mrs":
            self.click_webelement_base(TC1.MRS_TITLE)
        else:
            raise ValueError("Invalid Title Provided!!!")

        self.enter_values(TC1.PASSWORD, password)
        Select(self.find_webelement_base(TC1.DOB_DAYS)).select_by_value(day)
        Select(self.find_webelement_base(TC1.DOB_MONTHS)).select_by_value(month)
        Select(self.find_webelement_base(TC1.DOB_YEARS)).select_by_value(year)

    def select_checkboxes(self):
        self.click_webelement_base(TC1.NEWSLETTER)
        self.click_webelement_base(TC1.OPTIN)

    def fill_details_section_2(self, values):
        for loc_name, actual_loc in TC1.ADDRESS_INFO.items():
            if loc_name != "country":
                self.enter_values(actual_loc, values[loc_name])
            else:
                Select(self.find_webelement_base(actual_loc)).select_by_value(values[loc_name])

    def click_create_account(self):
        self.click_webelement_base(TC1.CREATE_ACCOUNT_BTN)

    def get_signup_acc_info_text(self):
        return self.get_webelement_text(TC1.SIGNUP_ACC_INFO)

    def get_account_created_text(self):
        return self.get_webelement_text(TC1.ACCOUNT_CREATED_TEXT)
