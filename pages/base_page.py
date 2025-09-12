from selenium.webdriver.common.action_chains import ActionChains
from utils.wait_util import WaitUtil

class BasePage(WaitUtil):

    def __init__(self, driver, timeout):
        self.driver = driver
        self.actions = ActionChains(self.driver)
        super().__init__(driver, timeout)

    def launch(self, url):
        self.driver.get(url)

    def get_title(self):
        return self.driver.title

    def get_url(self):
        return self.driver.current_url

    def get_webelement_text(self, locator):
        return self.find_webelement_with_wait(locator).text
    
    def find_webelement_base(self, locator):
        return self.find_webelement_with_wait(locator)
    
    def find_webelements_base(self, locator):
        return self.find_webelements_with_wait(locator)
    
    def click_webelement_base(self, locator):
        self.find_webelement_base(locator).click()

    def enter_values(self, locator, text):
        element = self.find_webelement_base(locator)
        element.clear()
        element.send_keys(text)

    def scroll_into_view(self, locator):
        element = self.find_webelement_base(locator)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
        return element

    def scroll_to_top(self):
        self.driver.execute_script("window.scrollTo(0, 0);")

    def scroll_to_bottom(self):
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    
    def find_presence_of_webelements(self, locator):
        return self.find_webelements_with_wait_presence(locator)
    
    def mouse_hover_with_wait_for_test_20(self, locator):
        element = self.scroll_into_view(locator)
        self.actions.move_to_element(element).click().perform()