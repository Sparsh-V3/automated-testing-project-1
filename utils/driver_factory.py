from selenium import webdriver

def get_driver(browser):
    browser_name = browser.lower()
    if browser_name == "chrome":
        return webdriver.Chrome()
    elif browser_name == "edge":
        return webdriver.Edge()
    elif browser_name == "firefox":
        return webdriver.Firefox()
    else:
        raise ValueError("Invalid Browser Name!!!")