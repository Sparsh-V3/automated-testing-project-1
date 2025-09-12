import pytest
from pages.page_6_contact_us_form import ContactUsFormPage
from config.config import Configurations
from time import sleep

@pytest.mark.usefixtures("init_driver")
class TestContactUsForm:

    VALUES = {
        "name": "Sparsh Vardhan",
        "email": "vardhansparsh46@gmail.com",
        "subject": "Information Query",
        "message": """Testing the website simply using:
1. Selenium
2. Pytest"""
    }

    def test_6_contact_us_form(self):

        test_6 = ContactUsFormPage(self.driver)
        test_6.launch(Configurations.BASE_URL)
        assert test_6.get_title() == "Automation Exercise"


        test_6.click_contact_us()
        test_6.verify_contact_us() == "GET IN TOUCH"

        test_6.enter_values_in_form(self.VALUES)
        test_6.upload_file("sample_image_1.jpeg")
        sleep(2)