from pages.AccountPage import AccountPage
from pages.BasePage import BasePage


class LoginPage(BasePage):
    """
        Page Object representing the Login page.

        Responsibilities:
        - store login page locators
        - expose actions related to login
        - provide a workflow method (login_to_application) used by tests

        Note:
        This page returns AccountPage after successful login to enable
        clean page chaining in tests.
    """
    def __init__(self, driver):
        # Initialize BasePage with the injected WebDriver instance
        super().__init__(driver)

    # --- Locators ---
    email_address_field_id = 'input-email'
    password_field_id = 'input-password'
    login_button_xpath = "//input[@value='Login']"

    # --- Atomic actions ---
    def enter_email_address(self, email_address):
        """
            Types the given email into the email input field.
            Keeping this separate improves reusability if other workflows
            need only partial login steps.
        """
        self.type_into_element(email_address, "email_address_field_id", self.email_address_field_id)

    def enter_password(self, password):
        """
            Types the given password into the password input field.
        """
        self.type_into_element(password, "password_field_id", self.password_field_id)

    def click_login_button(self):
        """
            Clicks the Login button.

            Returns:
                AccountPage: the next page object after a successful login.
        """
        self.element_click("login_button_xpath", self.login_button_xpath)
        return AccountPage(self.driver)

    # --- Workflow (business-level action) ---
    def login_to_application(self, email_address, password):
        """
            Full login workflow used in tests.

            Returns:
                AccountPage: allows tests to immediately assert on the account page.
        """
        self.enter_email_address(email_address)
        self.enter_password(password)
        return self.click_login_button()