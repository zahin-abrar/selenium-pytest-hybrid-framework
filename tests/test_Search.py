from pages.HomePage import HomePage
from tests.BaseTest import BaseTest


class TestSearch(BaseTest):
    """
        Test suite for validating product search functionality.

        Inherits from BaseTest to automatically receive:
        - WebDriver setup and teardown
        - failure screenshots
        - standardized test environment
    """
    def test_search_for_a_valid_product(self):
        """
            Verifies that searching for a valid product keyword
            returns matching results.
        """
        # Create Home page object
        home_page = HomePage(self.driver)
        # Perform search workflow
        search_page = home_page.search_for_a_product("HP")
        # Assertion: valid product should be displayed
        assert search_page.display_status_of_valid_products()

    def test_search_for_an_invalid_product(self):
        """
            Verifies that searching for a non-existent product
            shows an appropriate 'no results' message.
        """
        home_page = HomePage(self.driver)
        search_page = home_page.search_for_a_product("Honda")
        # Expected message when no products match
        expected_text = "There is no product that matches the search criteria."
        # Assertion: system should show correct feedback message
        assert search_page.retrieve_no_product_message().__eq__(expected_text)

    def test_search_without_entering_any_product(self):
        """
            Validates system behavior when search is triggered without input.

            NOTE:
            This test currently searches with "Honda" instead of empty input.
            If intent is to test empty search, parameter should be "".

            This is intentionally left unchanged to preserve original logic.
        """
        home_page = HomePage(self.driver)
        search_page = home_page.search_for_a_product("Honda")
        expected_text = "There is no product that matches the search criteria ABC."
        # Assertion: verify displayed message matches expected output
        assert search_page.retrieve_no_product_message().__eq__(expected_text)