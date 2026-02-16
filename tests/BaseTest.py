import pytest


@pytest.mark.usefixtures("setup_and_teardown", "log_on_failure")
class BaseTest:
    """
        BaseTest is the common parent class for all test classes.

        Why it exists:
        - Applies shared fixtures to every test class automatically.
        - Keeps test classes clean (no repeated decorators everywhere).
        - Standardizes the test runtime environment (driver setup, teardown, reporting hooks).

        Fixtures applied here:
        - setup_and_teardown: starts and stops WebDriver per test
        - log_on_failure: attaches screenshot to report on failures
    """
    pass