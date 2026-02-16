from pages.BasePage import BasePage


class SearchPage(BasePage):
    """
        Page Object representing the Search Results page.

        Responsibilities:
        - store locators related to search results
        - provide validation methods for search outcomes
        - abstract UI checks away from test files

        Tests should call methods from this class instead of interacting
        directly with WebDriver or locators.
    """
    def __init__(self, driver):
        # Initialize BasePage so this page can use reusable UI actions
        super().__init__(driver)

    # --- Locators ---
    # Locator representing a valid product result
    valid_hp_product_link_text = "HP LP3065"
    # Locator representing message shown when no products match search
    no_product_message_xpath = "//input[@id='button-search']/following-sibling::p"

    # --- Validation Methods ---
    def display_status_of_valid_products(self):
        """
            Checks whether a known valid product appears in search results.

            Used in positive test scenarios to verify that
            searching with a valid keyword returns results.

            Returns:
                 bool: True if product is visible, False otherwise.
        """
        return self.check_display_status_of_element("valid_hp_product_link_text", self.valid_hp_product_link_text)

    def retrieve_no_product_message(self):
        """
            Retrieves the message displayed when no products match the search.

            Used in negative test scenarios to verify system behavior
            for invalid or empty searches.

            Returns:
                str: text of the "no results" message.
        """
        return self.retrieve_element_text("no_product_message_xpath", self.no_product_message_xpath)