from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class WaitUtil:

    def __init__(self, driver, timeout=5):
        self.driver = driver
        self.timeout = timeout

    def find_webelement_with_wait(self, locator):
        return WebDriverWait(self.driver, self.timeout).until(EC.visibility_of_element_located(locator))
    
    def find_webelements_with_wait(self, locator):
        return WebDriverWait(self.driver, self.timeout).until(EC.visibility_of_all_elements_located(locator))
    
    def find_webelements_with_wait_presence(self, locator):
        return WebDriverWait(self.driver, self.timeout).until(EC.presence_of_all_elements_located(locator))