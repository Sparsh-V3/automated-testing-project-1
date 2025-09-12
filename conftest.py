import pytest
from utils.driver_factory import get_driver

@pytest.fixture(scope="class")
def init_driver(request):
    driver = get_driver("Chrome")
    driver.maximize_window()
    # driver.maximize_window()
    request.cls.driver = driver
    yield
    print("Closing the browser.")
    driver.quit()