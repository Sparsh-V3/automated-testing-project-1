from pages.base_page import BasePage
from locators.locators import TestCase15Locators as TC15
from selenium.webdriver.support.select import Select

class PlaceOrderRegisterBeforeCheckout(BasePage):

    def __init__(self, driver, timeout=5):
        super().__init__(driver, timeout)
        self.tc15 = TC15()

    def click_signup_login(self):
        self.click_webelement_base(TC15.SIGNUP_LOGIN)

    def enter_name_and_email(self, name, email):
        self.enter_values(self.tc15.get_instance_ref().NAME, name)
        self.enter_values(self.tc15.get_instance_ref().EMAIL, email)

    def click_signup_btn(self):
        self.click_webelement_base(self.tc15.get_instance_ref().SIGNUP_BTN)

    def fill_details_section_1(self, title, password, day, month, year):
        if title.lower() == "mr":
            self.click_webelement_base(self.tc15.get_instance_ref().MR_TITLE)
        elif title.lower() == "mrs":
            self.click_webelement_base(self.tc15.get_instance_ref().MRS_TITLE)
        else:
            raise ValueError("Invalid Title Provided!!!")

        self.enter_values(self.tc15.get_instance_ref().PASSWORD, password)
        Select(self.find_webelement_base(self.tc15.get_instance_ref().DOB_DAYS)).select_by_value(day)
        Select(self.find_webelement_base(self.tc15.get_instance_ref().DOB_MONTHS)).select_by_value(month)
        Select(self.find_webelement_base(self.tc15.get_instance_ref().DOB_YEARS)).select_by_value(year)

    def select_checkboxes(self):
        self.click_webelement_base(self.tc15.get_instance_ref().NEWSLETTER)
        self.click_webelement_base(self.tc15.get_instance_ref().OPTIN)

    def fill_details_section_2(self, values):
        for loc_name, actual_loc in self.tc15.get_instance_ref().ADDRESS_INFO.items():
            if loc_name != "country":
                self.enter_values(actual_loc, values[loc_name])
            else:
                Select(self.find_webelement_base(actual_loc)).select_by_value(values[loc_name])

    def click_create_account(self):
        self.click_webelement_base(self.tc15.get_instance_ref().CREATE_ACCOUNT_BTN)

    def get_account_created_text(self):
        return self.get_webelement_text(self.tc15.get_instance_ref().ACCOUNT_CREATED_TEXT)
    
    def click_on_continue(self):
        self.click_webelement_base(self.tc15.get_instance_ref().CONTINUE_BTN)

    def click_products_button(self):
        self.click_webelement_base(self.tc15.get_instance_ref().PRODUCT_PAGE)
    
    def add_products_to_cart(self):
        for item in range(1,5):
            self.scroll_into_view(self.tc15.get_instance_ref().specific_product_locator(item)).click()
            self.click_webelement_base(self.tc15.get_instance_ref().CONTINUE_SHOPPING)
    
    def click_on_cart(self):
        self.click_webelement_base(self.tc15.get_instance_ref().VIEW_CART)

    def verify_cart_page_displayed(self):
        return self.get_url()
    
    def proceed_to_checkout(self):
        self.click_webelement_base(self.tc15.get_instance_ref().PROCEED_TO_CHECKOUT)

    # verify Address Details and Review Your Order [On Hold]

    def enter_description_and_place_order(self, comments):
        self.enter_values(self.tc15.get_instance_ref().TEXTAREA, comments)
        self.click_webelement_base(self.tc15.get_instance_ref().PLACE_ORDER)
    
    def enter_payment_details(self, name, card_no, cvc, expiry_month, expiry_year):
        self.enter_values(self.tc15.get_instance_ref().NAME_ON_CARD, name)
        self.enter_values(self.tc15.get_instance_ref().CARD_NUMBER, card_no)
        self.enter_values(self.tc15.get_instance_ref().CVC, cvc)
        self.enter_values(self.tc15.get_instance_ref().EXPIRY_MONTH, expiry_month)
        self.enter_values(self.tc15.get_instance_ref().EXPIRY_YEAR, expiry_year)
    
    def pay_and_confirm_order(self):
        self.scroll_into_view(self.tc15.get_instance_ref().PAY_BUTTON).click()
    
    def verify_success_message(self):
        return self.get_webelement_text(self.tc15.get_instance_ref().CONGRATS_MESSAGE)
    
    def delete_account(self):
        self.click_webelement_base(self.tc15.get_instance_ref().DELETE_ACC)
    
    def verify_account_deleted(self):
        return self.get_webelement_text(self.tc15.get_instance_ref().ACCOUNT_DELETED)
