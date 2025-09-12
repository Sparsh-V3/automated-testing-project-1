from pages.base_page import BasePage
from locators.locators import TestCase24Locators as TC24
from selenium.webdriver.support.select import Select
from utils.file_handler_util import FileHandlerUtil

class DownloadInvoiceAfterPurchaseOrder(BasePage):

    def __init__(self, driver, timeout=5):
        super().__init__(driver, timeout)
        self.tc24 = TC24()

    def click_signup_login(self):
        self.click_webelement_base(self.tc24.get_instance_ref_23_locs().SIGNUP_LOGIN_BTN)

    def enter_name_and_email(self, name, email):
        self.enter_values(self.tc24.get_instance_ref_23_locs().NAME_INPUT, name)
        self.enter_values(self.tc24.get_instance_ref_23_locs().EMAIL_INPUT, email)
        self.click_webelement_base(self.tc24.get_instance_ref_23_locs().SIGNUP_BTN)

    def fill_signup_form(self, title, first_name, last_name, password, address1, address2, city, state, zipcode, country, mobile):
        if title.lower() == "mr":
            self.click_webelement_base(self.tc24.get_instance_ref_23_locs().MR_TITLE)
        elif title.lower() == "mrs":
            self.click_webelement_base(self.tc24.get_instance_ref_23_locs().MRS_TITLE)
        else:
            raise ValueError("Invalid Title Provided!!!")
        self.enter_values(self.tc24.get_instance_ref_23_locs().FIRST_NAME, first_name)
        self.enter_values(self.tc24.get_instance_ref_23_locs().LAST_NAME, last_name)
        self.enter_values(self.tc24.get_instance_ref_23_locs().PASSWORD_INPUT, password)
        self.click_webelement_base(self.tc24.get_instance_ref_23_locs().NEWSLETTER)
        self.click_webelement_base(self.tc24.get_instance_ref_23_locs().OPTIN)
        self.enter_values(self.tc24.get_instance_ref_23_locs().ADDRESS1_INPUT, address1)
        self.enter_values(self.tc24.get_instance_ref_23_locs().ADDRESS2_INPUT, address2)
        Select(self.find_webelement_base(self.tc24.get_instance_ref_23_locs().COUNTRY_SELECT)).select_by_value(country)
        self.enter_values(self.tc24.get_instance_ref_23_locs().CITY_INPUT, city)
        self.enter_values(self.tc24.get_instance_ref_23_locs().STATE_INPUT, state)
        self.enter_values(self.tc24.get_instance_ref_23_locs().ZIPCODE_INPUT, zipcode)
        self.enter_values(self.tc24.get_instance_ref_23_locs().MOBILE_INPUT, mobile)
        self.click_webelement_base(self.tc24.get_instance_ref_23_locs().CREATE_ACCOUNT_BTN)

    def verify_account_created(self):
        return self.get_webelement_text(self.tc24.get_instance_ref_23_locs().ACCOUNT_CREATED_TEXT)

    def click_continue_after_account(self):
        self.click_webelement_base(self.tc24.get_instance_ref_23_locs().CONTINUE_BTN)

    def verify_logged_in_as(self):
        return self.get_webelement_text(self.tc24.get_instance_ref_23_locs().LOGGED_IN_AS)
    
    def click_on_products(self):
        self.click_webelement_base(self.tc24.get_instance_ref_23_locs().PRODUCTS_BTN)

    def add_product_to_cart(self):
        self.scroll_into_view(self.tc24.get_instance_ref_23_locs().ADD_PRODUCT_BTN)
        self.click_webelement_base(self.tc24.get_instance_ref_23_locs().ADD_PRODUCT_BTN)

    def view_cart(self):
        self.click_webelement_base(self.tc24.get_instance_ref_23_locs().VIEW_CART_BTN)

    def verify_cart_page(self):
        return self.get_webelement_text(self.tc24.get_instance_ref_23_locs().CART_PAGE_HEADER)

    def proceed_to_checkout(self):
        self.click_webelement_base(self.tc24.get_instance_ref_23_locs().PROCEED_TO_CHECKOUT_BTN)

    def get_delivery_address(self):
        return [self.get_webelement_text(element) for element in self.tc24.get_instance_ref_23_locs().DELIVERY_ADDRESS_BOX] 
    
    def get_billing_address(self):
        return [self.get_webelement_text(element) for element in self.tc24.get_instance_ref_23_locs().BILLING_ADDRESS_BOX] 
    
    def enter_description_and_place_order(self, comments):
        self.enter_values(self.tc24.get_instance_ref_14_locs().TEXTAREA, comments)
        self.click_webelement_base(self.tc24.get_instance_ref_14_locs().PLACE_ORDER)
    
    def enter_payment_details(self, name, card_no, cvc, expiry_month, expiry_year):
        self.enter_values(self.tc24.get_instance_ref_14_locs().NAME_ON_CARD, name)
        self.enter_values(self.tc24.get_instance_ref_14_locs().CARD_NUMBER, card_no)
        self.enter_values(self.tc24.get_instance_ref_14_locs().CVC, cvc)
        self.enter_values(self.tc24.get_instance_ref_14_locs().EXPIRY_MONTH, expiry_month)
        self.enter_values(self.tc24.get_instance_ref_14_locs().EXPIRY_YEAR, expiry_year)
    
    def pay_and_confirm_order(self):
        self.click_webelement_base(self.tc24.get_instance_ref_14_locs().PAY_BUTTON)
    
    def verify_success_message(self):
        return self.get_webelement_text(self.tc24.get_instance_ref_14_locs().CONGRATS_MESSAGE)
    
    def download_invoice_and_verify(self):
        self.click_webelement_base(TC24.DOWNLOAD_INVOICE)
        return FileHandlerUtil.verify_download_file_path()