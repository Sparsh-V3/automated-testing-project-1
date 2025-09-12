from pages.base_page import BasePage
from locators.locators import TestCase14Locators as TC14
from selenium.webdriver.support.select import Select

class PlaceOrderRegisterWhileCheckout(BasePage):

    def __init__(self, driver, timeout=5):
        super().__init__(driver, timeout)
    
    def click_products_button(self):
        self.click_webelement_base(TC14.PRODUCT_PAGE)
    
    def add_products_to_cart(self):
        for item in range(1,5):
            self.scroll_into_view(TC14.specific_product_locator(item)).click()
            self.click_webelement_base(TC14.CONTINUE_SHOPPING)
    
    def click_on_cart(self):
        self.click_webelement_base(TC14.VIEW_CART)

    def verify_cart_page_displayed(self):
        return self.get_url()
    
    def proceed_to_checkout(self):
        self.click_webelement_base(TC14.PROCEED_TO_CHECKOUT)
    
    def register_and_login(self):
        self.click_webelement_base(TC14.REGISTER_AND_LOGIN)
    
    def enter_name_and_email(self, name, email):
        self.enter_values(TC14.NAME, name)
        self.enter_values(TC14.EMAIL, email)

    def click_signup_btn(self):
        self.click_webelement_base(TC14.SIGNUP_BTN)

    def fill_details_section_1(self, title, password, day, month, year):
        if title.lower() == "mr":
            self.click_webelement_base(TC14.MR_TITLE)
        elif title.lower() == "mrs":
            self.click_webelement_base(TC14.MRS_TITLE)
        else:
            raise ValueError("Invalid Title Provided!!!")

        self.enter_values(TC14.PASSWORD, password)
        Select(self.find_webelement_base(TC14.DOB_DAYS)).select_by_value(day)
        Select(self.find_webelement_base(TC14.DOB_MONTHS)).select_by_value(month)
        Select(self.find_webelement_base(TC14.DOB_YEARS)).select_by_value(year)

    def select_checkboxes(self):
        self.click_webelement_base(TC14.NEWSLETTER)
        self.click_webelement_base(TC14.OPTIN)

    def fill_details_section_2(self, values):
        for loc_name, actual_loc in TC14.ADDRESS_INFO.items():
            if loc_name != "country":
                self.enter_values(actual_loc, values[loc_name])
            else:
                Select(self.find_webelement_base(actual_loc)).select_by_value(values[loc_name])

    def click_create_account(self):
        self.click_webelement_base(TC14.CREATE_ACCOUNT_BTN)

    def get_account_created_text(self):
        return self.get_webelement_text(TC14.ACCOUNT_CREATED_TEXT)

    def click_on_continue(self):
        self.click_webelement_base(TC14.CONTINUE_BTN)

    def get_logged_in_user_text(self):
        return self.get_webelement_text(TC14.LOGGED_IN_USER_LOCATOR)
    
    # verify Address Details and Review Your Order [On Hold]

    def enter_description_and_place_order(self, comments):
        self.enter_values(TC14.TEXTAREA, comments)
        self.click_webelement_base(TC14.PLACE_ORDER)
    
    def enter_payment_details(self, name, card_no, cvc, expiry_month, expiry_year):
        self.enter_values(TC14.NAME_ON_CARD, name)
        self.enter_values(TC14.CARD_NUMBER, card_no)
        self.enter_values(TC14.CVC, cvc)
        self.enter_values(TC14.EXPIRY_MONTH, expiry_month)
        self.enter_values(TC14.EXPIRY_YEAR, expiry_year)
    
    def pay_and_confirm_order(self):
        self.click_webelement_base(TC14.PAY_BUTTON)
    
    def verify_success_message(self):
        return self.get_webelement_text(TC14.CONGRATS_MESSAGE)
    
    def delete_account(self):
        self.click_webelement_base(TC14.DELETE_ACC)
    
    def verify_account_deleted(self):
        return self.get_webelement_text(TC14.ACCOUNT_DELETED)
