from pages.base_page import BasePage
from locators.locators import TestCase23Locators as TC23
from selenium.webdriver.support.select import Select

class VerifyAddressCheckoutPage(BasePage):

    def __init__(self, driver, timeout=5):
        super().__init__(driver, timeout)

    def click_signup_login(self):
        self.click_webelement_base(TC23.SIGNUP_LOGIN_BTN)

    def enter_name_and_email(self, name, email):
        self.enter_values(TC23.NAME_INPUT, name)
        self.enter_values(TC23.EMAIL_INPUT, email)
        self.click_webelement_base(TC23.SIGNUP_BTN)

    def fill_signup_form(self, title, first_name, last_name, password, address1, address2, city, state, zipcode, country, mobile):
        if title.lower() == "mr":
            self.click_webelement_base(TC23.MR_TITLE)
        elif title.lower() == "mrs":
            self.click_webelement_base(TC23.MRS_TITLE)
        else:
            raise ValueError("Invalid Title Provided!!!")
        self.enter_values(TC23.FIRST_NAME, first_name)
        self.enter_values(TC23.LAST_NAME, last_name)
        self.enter_values(TC23.PASSWORD_INPUT, password)
        self.click_webelement_base(TC23.NEWSLETTER)
        self.click_webelement_base(TC23.OPTIN)
        self.enter_values(TC23.ADDRESS1_INPUT, address1)
        self.enter_values(TC23.ADDRESS2_INPUT, address2)
        Select(self.find_webelement_base(TC23.COUNTRY_SELECT)).select_by_value(country)
        self.enter_values(TC23.CITY_INPUT, city)
        self.enter_values(TC23.STATE_INPUT, state)
        self.enter_values(TC23.ZIPCODE_INPUT, zipcode)
        self.enter_values(TC23.MOBILE_INPUT, mobile)
        self.click_webelement_base(TC23.CREATE_ACCOUNT_BTN)

    def verify_account_created(self):
        return self.get_webelement_text(TC23.ACCOUNT_CREATED_TEXT)

    def click_continue_after_account(self):
        self.click_webelement_base(TC23.CONTINUE_BTN)

    def verify_logged_in_as(self):
        return self.get_webelement_text(TC23.LOGGED_IN_AS)
    
    def click_on_products(self):
        self.click_webelement_base(TC23.PRODUCTS_BTN)

    def add_product_to_cart(self):
        self.scroll_into_view(TC23.ADD_PRODUCT_BTN)
        self.click_webelement_base(TC23.ADD_PRODUCT_BTN)

    def view_cart(self):
        self.click_webelement_base(TC23.VIEW_CART_BTN)

    def verify_cart_page(self):
        return self.get_webelement_text(TC23.CART_PAGE_HEADER)

    def proceed_to_checkout(self):
        self.click_webelement_base(TC23.PROCEED_TO_CHECKOUT_BTN)

    def get_delivery_address(self):
        return [self.get_webelement_text(element) for element in TC23.DELIVERY_ADDRESS_BOX] 
    
    def get_billing_address(self):
        return [self.get_webelement_text(element) for element in TC23.BILLING_ADDRESS_BOX] 

    def delete_account(self):
        self.click_webelement_base(TC23.DELETE_ACCOUNT_BTN)

    def verify_account_deleted(self):
        return self.get_webelement_text(TC23.ACCOUNT_DELETED_TEXT)

    def continue_after_delete(self):
        self.click_webelement_base(TC23.CONTINUE_DELETED_BTN)