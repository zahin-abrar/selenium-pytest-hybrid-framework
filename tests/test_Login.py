import time

import pytest

from pages.HomePage import HomePage
from tests.BaseTest import BaseTest
from utilities import ExcelUtils


class TestLogin(BaseTest):
    """
        Test suite for validating login functionality.

        Inherits from BaseTest so that:
        - WebDriver setup/teardown runs automatically
        - screenshots are captured on failure
        - test environment is standardized
    """
    @pytest.mark.parametrize("email_address, password", ExcelUtils.get_data_from_excel("ExcelFiles/TestData.xlsx", "LoginTest"))
    def test_login_with_valid_credentials(self, email_address, password):
        """
            Validates that a user can log in successfully using valid credentials.

            Data Source:
            Credentials are read dynamically from Excel file,
            allowing this single test to run multiple times with different inputs.

            Flow:
            HomePage → LoginPage → AccountPage → Assertion
        """
        # Create Home page object
        home_page = HomePage(self.driver)
        # Navigate to Login page via Home page workflow
        login_page = home_page.navigate_to_login_page()
        # Perform login action and navigate to Account page
        account_page = login_page.login_to_application(email_address, password)
        # Temporary wait (used here to visually observe navigation during execution)
        time.sleep(3)
        # Assertion: verify successful login by checking account page element
        assert account_page.display_status_of_edit_your_account_information_option()