from selenium.webdriver.common.by import By

class TestCase1Locators:
    # Signup section
    SIGNUP_LOGIN = (By.XPATH, '//a[text()=" Signup / Login"]')
    SIGNUP_HEADING = (By.XPATH, '//div[@class="signup-form"]/descendant::h2')
    NAME = (By.XPATH, '//input[@data-qa="signup-name"]')
    EMAIL = (By.XPATH, '//input[@data-qa="signup-email"]')
    SIGNUP_BTN = (By.XPATH, '//button[text()="Signup"]')

    # Advanced Signup Section
    SIGNUP_ACC_INFO = (By.XPATH, '//div[@class="login-form"]//b')
    MR_TITLE = (By.ID, "id_gender1")
    MRS_TITLE = (By.ID, "id_gender2")
    PASSWORD = (By.XPATH, '//input[@name="password"]')

    # DOB section
    DOB_DAYS = (By.ID, "days")
    DOB_MONTHS = (By.ID, "months")
    DOB_YEARS = (By.ID, "years")

    # checkboxes section
    NEWSLETTER = (By.ID, "newsletter")
    OPTIN = (By.ID, "optin")

    # Address section
    ADDRESS_INFO = {
        "first_name": (By.ID, "first_name"),
        "last_name": (By.ID, "last_name"),
        "company": (By.ID, "company"),
        "address1": (By.ID, "address1"),
        "address2": (By.ID, "address2"),
        "country": (By.ID, "country"),
        "state": (By.ID, "state"),
        "city": (By.ID, "city"),
        "zipcode": (By.ID, "zipcode"),
        "mobile_number": (By.ID, "mobile_number")
    }

    # Final
    CREATE_ACCOUNT_BTN = (By.XPATH, '//button[@data-qa="create-account"]')
    ACCOUNT_CREATED_TEXT = (By.XPATH, '//*[@id="form"]/div/div/div/h2/b')

class TestCase2Locators:

    SIGNUP_LOGIN_LOCATOR = (By.XPATH, '//a[text()=" Signup / Login"]')
    LOGIN_HEADING_LOCATOR = (By.XPATH, '//div[@class="login-form"]/h2')
    LOGIN_EMAIL_LOCATOR = (By.XPATH, '//input[@data-qa="login-email"]')
    LOGIN_PASSWORD_LOCATOR = (By.XPATH, '//input[@data-qa="login-password"]')
    LOGIN_BUTTON_LOCATOR = (By.XPATH, '//button[@data-qa="login-button"]')
    LOGGED_IN_USER_LOCATOR = (By.XPATH, '//*[@id="header"]/div/div/div/div[2]/div/ul/li[10]/a')


class TestCase3Locators:

    SIGNUP_LOGIN_LOCATOR = (By.XPATH, '//a[text()=" Signup / Login"]')
    LOGIN_HEADING_LOCATOR = (By.XPATH, '//div[@class="login-form"]/h2')
    LOGIN_EMAIL_LOCATOR = (By.XPATH, '//input[@data-qa="login-email"]')
    LOGIN_PASSWORD_LOCATOR = (By.XPATH, '//input[@data-qa="login-password"]')
    LOGIN_BUTTON_LOCATOR = (By.XPATH, '//button[@data-qa="login-button"]')
    ERROR_CREDENTIALS_LOCATOR = (By.XPATH, '//*[@id="form"]/div/div/div[1]/div/form/p')

class TestCase4Locators:

    SIGNUP_LOGIN_LOCATOR = (By.XPATH, '//a[text()=" Signup / Login"]')
    LOGIN_HEADING_LOCATOR = (By.XPATH, '//div[@class="login-form"]/h2')
    LOGIN_EMAIL_LOCATOR = (By.XPATH, '//input[@data-qa="login-email"]')
    LOGIN_PASSWORD_LOCATOR = (By.XPATH, '//input[@data-qa="login-password"]')
    LOGIN_BUTTON_LOCATOR = (By.XPATH, '//button[@data-qa="login-button"]')
    LOGGED_IN_USER_LOCATOR = (By.XPATH, '//*[@id="header"]/div/div/div/div[2]/div/ul/li[10]/a')
    LOGOUT_LOCATOR = (By.XPATH, '//a[@href="/logout"]')

class TestCase5Locators:

    SIGNUP_LOGIN_LOCATOR = (By.XPATH, '//a[text()=" Signup / Login"]')
    SIGNUP_HEADING_LOCATOR = (By.XPATH, '//div[@class="signup-form"]/descendant::h2')
    NAME_LOCATOR = (By.XPATH, '//input[@data-qa="signup-name"]')
    EMAIL_LOCATOR = (By.XPATH, '//input[@data-qa="signup-email"]')
    PASSWORD_LOCATOR = (By.XPATH, '//input[@name="password"]')
    SIGNUP_BTN_LOCATOR = (By.XPATH, '//button[text()="Signup"]')
    EMAIL_EXISTS_LOCATOR = (By.XPATH, '//p[contains(text(), "already exist!")]')

class TestCase6Locators:

    CONTACT_US_LOCATOR = (By.XPATH, '//a[@href="/contact_us"]')
    GET_IN_TOUCH_LOCATOR = (By.XPATH, '//h2[text()="Get In Touch"]')
    FORM_ELEMENTS_LOCATOR = {
        "name": (By.XPATH, '//input[@data-qa="name"]'),
        "email": (By.XPATH, '//input[@data-qa="email"]'),
        "subject": (By.XPATH, '//input[@data-qa="subject"]'),
        "message": (By.XPATH, '//textarea[@data-qa="message"]')
    }
    UPLOAD_FILE_LOCATOR = (By.XPATH, '//input[@name="upload_file"]')
    SUBMIT_BTN_LOCATOR = (By.XPATH, '//input[@data-qa="submit-button"]')

class TestCase7Locators:

    TEST_CASES_LOCATOR = (By.XPATH, '//a[@href="/test_cases"]')
    
class TestCase8Locators:

    PRODUCTS_LOCATOR = (By.XPATH, '//a[@href="/products"]')
    PRODUCT_1_DETAILS_LOCATOR = (By.XPATH, '//a[contains(text(),"View Product")]')
    PRODUCT_1_SUMMARY = {
        "name": (By.XPATH, '//h2[text()="Blue Top"]'),
        "category": (By.XPATH, '//p[contains(text(),"Women")]'),
        "price": (By.XPATH, '//span[contains(text(),"Rs")]'),
        "availability": (By.XPATH, '//p[contains(text(),"In Stock")]'),
        "condition": (By.XPATH, '//p[contains(text(),"New")]'),
        "brand": (By.XPATH, '//p[contains(text(),"Polo")]')
    }

class TestCase9Locators:

    PRODUCTS_LOCATOR = (By.XPATH, '//a[@href="/products"]')
    SEARCH = (By.ID, 'search_product')
    SEARCH_BTN = (By.ID, 'submit_search')
    SEARCHED_HEADING = (By.XPATH, '//h2[contains(text(),"Searched")]')
    SEARCHED_PRODUCT = (By.CLASS_NAME, "features_items")

class TestCase10Locators:

    SUBSCRIPTION_TEXT = (By.XPATH, '//div[@class="single-widget"]/h2')
    EMAIL_INPUT = (By.ID, "susbscribe_email")
    ARROW_BTN = (By.ID, "subscribe")
    SUBSCRIPTION_ALERT = (By.CSS_SELECTOR, ".alert-success.alert")

class TestCase11Locators:

    CART_PAGE = (By.CSS_SELECTOR, "a[href*='view_cart']")
    SUBSCRIPTION_TEXT = (By.XPATH, '//div[@class="single-widget"]/h2')
    EMAIL_INPUT = (By.ID, "susbscribe_email")
    ARROW_BTN = (By.ID, "subscribe")
    SUBSCRIPTION_ALERT = (By.CSS_SELECTOR, ".alert-success.alert")

class TestCase12Locators:

    PRODUCT_PAGE = (By.CSS_SELECTOR, 'a[href*="products"]')
    PRODUCT_1_ADD = (By.XPATH, '//a[@data-product-id="1"]')
    CONTINUE_SHOPPING = (By.XPATH, '//button[text()="Continue Shopping"]')
    PRODUCT_2_ADD = (By.XPATH, '//a[@data-product-id="2"]')
    VIEW_CART = (By.CSS_SELECTOR, 'a[href*="view_cart"]')
    TABLE_BODY_CONTENTS = (By.XPATH, '//table[@id="cart_info_table"]/tbody/*')
    PRICE = (By.CLASS_NAME, "cart_price")
    PRICE = (By.CLASS_NAME, "cart_price")
    QUANTITY = (By.CLASS_NAME, "cart_quantity")
    TOTAL = (By.CLASS_NAME, "cart_total")

class TestCase13Locators:

    PRODUCT_PAGE = (By.CSS_SELECTOR, 'a[href*="products"]')
    VIEW_PRODUCT = (By.CSS_SELECTOR, 'a[href="/product_details/1"]')
    INPUT_QUANTITY = (By.ID, "quantity")
    ADD_TO_CART = (By.CSS_SELECTOR, ".btn.btn-default.cart")
    VIEW_CART = (By.XPATH, '//a[@href="/view_cart"]/u')
    QUANTITY_BUTTON = (By.XPATH, '//td[@class="cart_quantity"]/button')

class TestCase14Locators:

    PRODUCT_PAGE = (By.CSS_SELECTOR, 'a[href*="products"]')
    VIEW_CART = (By.CSS_SELECTOR, 'a[href="/view_cart"]')
    CONTINUE_SHOPPING = (By.XPATH, '//button[text()="Continue Shopping"]')
    PROCEED_TO_CHECKOUT = (By.XPATH, '//a[text()="Proceed To Checkout"]')
    REGISTER_AND_LOGIN = (By.XPATH, '//a[@href="/login"]/u[text()="Register / Login"]')
    NAME = (By.XPATH, '//input[@data-qa="signup-name"]')
    EMAIL = (By.XPATH, '//input[@data-qa="signup-email"]')
    SIGNUP_BTN = (By.XPATH, '//button[text()="Signup"]')

    # Advanced Signup Section
    SIGNUP_ACC_INFO = (By.XPATH, '//div[@class="login-form"]//b')
    MR_TITLE = (By.ID, "id_gender1")
    MRS_TITLE = (By.ID, "id_gender2")
    PASSWORD = (By.XPATH, '//input[@name="password"]')

    # DOB section
    DOB_DAYS = (By.ID, "days")
    DOB_MONTHS = (By.ID, "months")
    DOB_YEARS = (By.ID, "years")

    # checkboxes section
    NEWSLETTER = (By.ID, "newsletter")
    OPTIN = (By.ID, "optin")

    # Address section
    ADDRESS_INFO = {
        "first_name": (By.ID, "first_name"),
        "last_name": (By.ID, "last_name"),
        "company": (By.ID, "company"),
        "address1": (By.ID, "address1"),
        "address2": (By.ID, "address2"),
        "country": (By.ID, "country"),
        "state": (By.ID, "state"),
        "city": (By.ID, "city"),
        "zipcode": (By.ID, "zipcode"),
        "mobile_number": (By.ID, "mobile_number")
    }

    # Final
    CREATE_ACCOUNT_BTN = (By.XPATH, '//button[@data-qa="create-account"]')
    ACCOUNT_CREATED_TEXT = (By.XPATH, '//*[@id="form"]/div/div/div/h2/b')

    CONTINUE_BTN = (By.XPATH, '//a[@data-qa="continue-button"]')
    LOGGED_IN_USER_LOCATOR = (By.XPATH, '//*[@id="header"]/div/div/div/div[2]/div/ul/li[10]/a')

    TEXTAREA = (By.TAG_NAME, "textarea")
    PLACE_ORDER = (By.CSS_SELECTOR, 'a[href*="payment"]')

    # payment details
    NAME_ON_CARD = (By.CSS_SELECTOR, 'input[data-qa="name-on-card"]')
    CARD_NUMBER = (By.CSS_SELECTOR, 'input[data-qa="card-number"]')
    CVC = (By.CSS_SELECTOR, 'input[data-qa="cvc"]')
    EXPIRY_MONTH = (By.CSS_SELECTOR, 'input[data-qa="expiry-month"]')
    EXPIRY_YEAR = (By.CSS_SELECTOR, 'input[data-qa="expiry-year"]')
    PAY_BUTTON = (By.CSS_SELECTOR, 'button[data-qa="pay-button"]')

    CONGRATS_MESSAGE = (By.XPATH, '//p[contains(text(),"Congratulations")]')
    DELETE_ACC = (By.CSS_SELECTOR, 'a[href^="/delete"]')
    ACCOUNT_DELETED = (By.CSS_SELECTOR, 'h2[data-qa="account-deleted"]')

    @classmethod
    def specific_product_locator(cls, item):
        return (By.CSS_SELECTOR, f'a[data-product-id="{item}"]')

class TestCase15Locators:

    SIGNUP_LOGIN = (By.XPATH, '//a[text()=" Signup / Login"]')

    def __init__(self):
        self.test_14_locs = TestCase14Locators()

    def get_instance_ref(self):
        return self.test_14_locs
    
class TestCase16Locators:
    
    def __init__(self):
        self.test_2_locs = TestCase2Locators()
        self.test_14_locs = TestCase14Locators()
    
    def get_instance_ref_loc_2(self):
        return self.test_2_locs
    
    def get_instance_ref_loc_14(self):
        return self.test_14_locs

class TestCase17Locators:

    EMPTY_CART = (By.ID, "empty_cart")

    def __init__(self):
        self.test_14_locs = TestCase14Locators()
    
    def get_instance_ref_loc_14(self):
        return self.test_14_locs
    
    @classmethod
    def specific_product_locator(cls, item):
        return (By.CSS_SELECTOR, f'a[data-product-id="{item}"]')

class TestCase18Locators:

    PRODUCTS_LOCATOR = (By.XPATH, '//a[@href="/products"]')
    CATEGORY = (By.XPATH, '//div[@class="left-sidebar"]/h2')
    CATEGORY_WOMEN = (By.CSS_SELECTOR, 'a[href*="Women"]')
    WOMEN_SUB_CATEGORY_DRESS = (By.XPATH, '//a[text()="Dress "]')
    CATEGORY_TITLE = (By.XPATH, '//div[@class="features_items"]/h2')
    CATEGORY_MEN = (By.CSS_SELECTOR, 'a[href*="Men"]')
    MEN_SUB_CATEGORY_TSHIRT = (By.XPATH, '//a[text()="Tshirts "]')

class TestCase19Locators:

    PRODUCTS_LOCATOR = (By.XPATH, '//a[@href="/products"]')
    BRANDS = (By.XPATH, '//div[@class="brands_products"]/h2')
    BRAND_H_and_M = (By.CSS_SELECTOR, 'a[href*="H&M"]')
    BRAND_POLO = (By.CSS_SELECTOR, 'a[href*="Polo"]')
    BRAND_PRODUCTS = (By.XPATH, '//div[@class="features_items"]/div')

class TestCase20Locators:

    PRODUCTS_LOCATOR = (By.XPATH, '//a[@href="/products"]')
    SEARCH_INPUT = (By.ID, "search_product")
    SEARCH_BTN = (By.ID, "submit_search")
    SEARCHED_PRODUCTS_HEADING = (By.XPATH, '//h2[text()="Searched Products"]')
    SEARCHED_PRODUCTS = (By.XPATH, '//div[@class="features_items"]/div')
    CONTINUE_SHOPPING = (By.XPATH, '//button[text()="Continue Shopping"]')
    CART = (By.XPATH, '(//a[@href="/view_cart"])[1]')
    CART_PRODUCTS = (By.XPATH, '//tbody/tr')
    SIGNUP_LOGIN = (By.XPATH, '(//a[@href="/login"])[1]')
    LOGIN_EMAIL_LOCATOR = (By.XPATH, '//input[@data-qa="login-email"]')
    LOGIN_PASSWORD_LOCATOR = (By.XPATH, '//input[@data-qa="login-password"]')
    LOGIN_BUTTON_LOCATOR = (By.XPATH, '//button[@data-qa="login-button"]')
    CART_BODY = (By.XPATH, '//tbody/tr')
    EMPTY_CART = (By.ID, "empty_cart")

    @classmethod
    def specific_product_locator(cls, item):
        return (By.XPATH, f'(//a[@class="btn btn-default add-to-cart"])[{item}]')
    
    @classmethod
    def remove_specific_product(cls, item):
        return (By.XPATH, f'(//a[@class="cart_quantity_delete"])[{item}]')
    
class TestCase21Locators:

    PRODUCTS_LOCATOR = (By.XPATH, '//a[@href="/products"]')
    VIEW_PRODUCT = (By.XPATH, '(//a[@href="/product_details/1"])[1]')
    WRITE_REVIEW_HEADING = (By.XPATH, '//a[text()="Write Your Review"]')
    NAME = (By.ID, 'name')
    EMAIL = (By.ID, 'email')
    REVIEW = (By.ID, 'review')
    SUBMIT_REVIEW = (By.ID, 'button-review')
    REVIEW_SUBMITTED = (By.XPATH, '//span[text()="Thank you for your review."]')

class TestCase22Locators:

    RECOMMENDED_ITEMS = (By.XPATH, '//h2[text()="recommended items"]')
    RECOMMENDED_ITEM_TO_CART = (By.XPATH, '//div[@class="recommended_items"]//a[@data-product-id="4"]')
    VIEW_CART = (By.XPATH, '//a[@href="/view_cart"]/u')
    CART_ITEM = (By.XPATH, '//tbody/tr')

class TestCase23Locators:

    SIGNUP_LOGIN_BTN = (By.XPATH, "//a[text()=' Signup / Login']")
    NAME_INPUT = (By.NAME, "name")
    EMAIL_INPUT = (By.XPATH, "//input[@data-qa='signup-email']")
    SIGNUP_BTN = (By.XPATH, "//button[@data-qa='signup-button']")
    MR_TITLE = (By.ID, "id_gender1")
    MRS_TITLE = (By.ID, "id_gender2")
    PASSWORD_INPUT = (By.ID, "password")
    NEWSLETTER = (By.ID, "newsletter")
    OPTIN = (By.ID, "optin")
    FIRST_NAME = (By.ID, "first_name")
    LAST_NAME = (By.ID, "last_name")
    ADDRESS1_INPUT = (By.ID, "address1")
    ADDRESS2_INPUT = (By.ID, "address2")
    CITY_INPUT = (By.ID, "city")
    STATE_INPUT = (By.ID, "state")
    ZIPCODE_INPUT = (By.ID, "zipcode")
    COUNTRY_SELECT = (By.ID, "country")
    MOBILE_INPUT = (By.ID, "mobile_number")
    CREATE_ACCOUNT_BTN = (By.XPATH, "//button[@data-qa='create-account']")

    ACCOUNT_CREATED_TEXT = (By.XPATH, "//h2[@data-qa='account-created']")
    CONTINUE_BTN = (By.XPATH, "//a[@data-qa='continue-button']")
    LOGGED_IN_AS = (By.XPATH, "//a[contains(text(),'Logged in as')]")
    PRODUCTS_BTN = (By.XPATH, '//a[contains(text(),"Products")]')
    ADD_PRODUCT_BTN = (By.XPATH, "(//a[contains(@class,'add-to-cart')])[1]")
    VIEW_CART_BTN = (By.XPATH, "//u[text()='View Cart']")
    CART_PAGE_HEADER = (By.XPATH, "//li[@class='active' and text()='Shopping Cart']")
    PROCEED_TO_CHECKOUT_BTN = (By.XPATH, "//a[text()='Proceed To Checkout']")

    DELIVERY_ADDRESS_BOX = [
        (By.XPATH, '(//ul[@id="address_delivery"]/li)[2]'),
        (By.XPATH, '(//ul[@id="address_delivery"]/li)[4]'),
        (By.XPATH, '(//ul[@id="address_delivery"]/li)[6]'),
        (By.XPATH, '(//ul[@id="address_delivery"]/li)[7]'),
        (By.XPATH, '(//ul[@id="address_delivery"]/li)[8]'),
    ]

    BILLING_ADDRESS_BOX = [
        (By.XPATH, '(//ul[@id="address_invoice"]/li)[2]'),
        (By.XPATH, '(//ul[@id="address_invoice"]/li)[4]'),
        (By.XPATH, '(//ul[@id="address_invoice"]/li)[6]'),
        (By.XPATH, '(//ul[@id="address_invoice"]/li)[7]'),
        (By.XPATH, '(//ul[@id="address_invoice"]/li)[8]'),
    ]

    DELETE_ACCOUNT_BTN = (By.XPATH, "//a[text()=' Delete Account']")
    ACCOUNT_DELETED_TEXT = (By.XPATH, "//h2[@data-qa='account-deleted']")
    CONTINUE_DELETED_BTN = (By.XPATH, "//a[@data-qa='continue-button']")
    
class TestCase24Locators:

    DOWNLOAD_INVOICE = (By.XPATH, '//a[text()="Download Invoice"]')

    def __init__(self):
       self.test_14_locs = TestCase14Locators()
       self.test_23_locs =  TestCase23Locators()

    def get_instance_ref_14_locs(self):
        return self.test_14_locs
    
    def get_instance_ref_23_locs(self):
        return self.test_23_locs

class TestCase25Locators:

    SUBSCRIPTION = (By.XPATH, '//h2[text()="Subscription"]')
    ARROW_UP = (By.ID, 'scrollUp')
    MAIN_SUB_TITLE = (By.XPATH, '(//div[@class="col-sm-6"]/h2)[1]')

class TestCase26Locators:

    SUBSCRIPTION = (By.XPATH, '//h2[text()="Subscription"]')
    MAIN_SUB_TITLE = (By.XPATH, '(//div[@class="col-sm-6"]/h2)[1]')