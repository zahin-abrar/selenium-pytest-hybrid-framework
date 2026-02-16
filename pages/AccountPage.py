from pages.BasePage import BasePage


class AccountPage(BasePage):
    """
        Page Object representing the user Account page.

        Purpose:
        This page is typically reached after a successful login.
        It provides verification methods used by tests to confirm
        that authentication succeeded and the correct page loaded.

        Design Principle:
        Page classes should expose validation methods instead of letting
        tests directly inspect elements.
    """
    def __init__(self, driver):
        # Initialize BasePage to inherit reusable Selenium actions
        super().__init__(driver)

    # --- Locators ---
    # This locator identifies an element that should only be visible
    # when the user is successfully logged in.
    edit_your_account_information_link_text = "Edit your account information"

    def display_status_of_edit_your_account_information_option(self):
        """
            Verifies whether the account information link is displayed.

            Why this matters:
            This method is used as a login success assertion in tests.
            If this element is visible, it indicates login was successful
            and the Account page loaded correctly.

            Returns:
                bool: True if element is visible, False otherwise.
        """
        return self.check_display_status_of_element("edit_your_account_information_link_text", self.edit_your_account_information_link_text)