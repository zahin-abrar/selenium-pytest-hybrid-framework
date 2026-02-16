from selenium.webdriver.common.by import By


class BasePage:
    """
        BasePage acts as the core engine for all page classes.

        It provides reusable wrapper methods for Selenium interactions,
        allowing child page classes to perform actions without directly
        calling WebDriver methods.

        Benefits:
        - Reduces code duplication
        - Centralizes locator handling
        - Improves maintainability
    """
    def __init__(self, driver):
        # Driver is injected from test layer via fixtures
        self.driver = driver

    def type_into_element(self, text, locator_name, locator_value):
        """
            Enters text into an element after clicking and clearing it.
            Centralized typing logic ensures consistent behavior across pages.
        """
        element = self.get_element(locator_name, locator_value)
        element.click()
        element.clear()
        element.send_keys(text)

    def element_click(self, locator_name, locator_value):
        """
            Performs click action using centralized locator resolution.
        """
        element = self.get_element(locator_name, locator_value)
        element.click()

    def check_display_status_of_element(self, locator_name, locator_value):
        """
            Returns True if element is visible, False otherwise.
            Useful for assertions in tests.
        """
        element = self.get_element(locator_name, locator_value)
        return element.is_displayed()

    def retrieve_element_text(self, locator_name, locator_value):
        """
            Returns visible text of an element.
            Used for validation messages and UI content verification.
        """
        element = self.get_element(locator_name, locator_value)
        return element.text

    def get_element(self, locator_name, locator_value):
        """
            Centralized locator resolver.

            Determines locator strategy dynamically based on
            naming convention of locator variable.

            Example:
            email_field_id -> ID locator
            login_button_xpath -> XPATH locator

            This design prevents repeating locator logic across pages.
        """
        element = None

        if locator_name.endswith('_id'):
            element = self.driver.find_element(By.ID, locator_value)
        elif locator_name.endswith('_name'):
            element = self.driver.find_element(By.NAME, locator_value)
        elif locator_name.endswith('_xpath'):
            element = self.driver.find_element(By.XPATH, locator_value)
        elif locator_name.endswith('_css'):
            element = self.driver.find_element(By.CSS_SELECTOR, locator_value)
        elif locator_name.endswith('_link_text'):
            element = self.driver.find_element(By.LINK_TEXT, locator_value)

        return element