import pytest
from pages.page_7_verify_test_cases_page import VerifyTestCasesPage
from config.config import Configurations
from time import sleep

@pytest.mark.usefixtures("init_driver")
class TestVerifyTestCasesPage:

    def test_7_verify_test_cases_page(self):

        test_7 = VerifyTestCasesPage(self.driver)
        
        test_7.launch(Configurations.BASE_URL)
        assert test_7.get_title() == "Automation Exercise"

        test_7.click_on_test_cases()
        test_7.verify_test_cases_page()
        sleep(2)