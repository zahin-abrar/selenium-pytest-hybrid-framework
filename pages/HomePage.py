from pages.BasePage import BasePage
from pages.LoginPage import LoginPage
from pages.SearchPage import SearchPage


class HomePage(BasePage):
    """
        Page Object representing the application's Home page.

        This class holds:
        - locators for Home page elements
        - actions a user can perform on the Home page
        - higher-level workflows that combine multiple actions

        It inherits common Selenium interaction methods from BasePage.
    """
    def __init__(self, driver):
        # Initialize BasePage with the injected WebDriver instance
        super().__init__(driver)

    # --- Locators (kept centralized to avoid hardcoding inside tests) ---
    search_box_field_name = "search"
    search_button_xpath = "/html/body/header/div/div/div[2]/div/span/button"
    my_account_drop_menu_xpath = "/html/body/nav/div/div[2]/ul/li[2]/a/span[1]"
    login_option_link_text = "Login"

    # --- Atomic actions (single UI interaction per method) ---
    def enter_product_info_into_search_box_field(self, product_name):
        """
            Types a product name into the search field.
            This is kept as a separate action so it can be reused in other workflows.
        """
        self.type_into_element(product_name, "search_box_field_name", self.search_box_field_name)

    def click_on_search_button(self):
        """
            Clicks the search button.

            Returns:
                SearchPage: next page object after navigation.
        """
        self.element_click("search_button_xpath", self.search_button_xpath)
        return SearchPage(self.driver)

    def click_on_my_account_drop_menu(self) :
        """
            Opens the 'My Account' dropdown menu.
        """
        self.element_click("my_account_drop_menu_xpath", self.my_account_drop_menu_xpath)

    def select_login_option(self):
        """
            Selects the 'Login' option from the account dropdown.

            Returns:
                LoginPage: next page object after navigation.
        """
        self.element_click("login_option_link_text", self.login_option_link_text)
        return LoginPage(self.driver)

    # --- Workflows (multiple actions combined into one business step) ---
    def search_for_a_product(self, product_name):
        """
            Workflow: Search for a product from the Home page.

            This method reduces duplicate steps in tests and makes tests more readable.
        """
        self.enter_product_info_into_search_box_field(product_name)
        return self.click_on_search_button()

    def navigate_to_login_page(self):
        """
            Workflow: Navigate from Home page to Login page.
        """
        self.click_on_my_account_drop_menu()
        return self.select_login_option()
