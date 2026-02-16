import allure
import pytest
from allure_commons.types import AttachmentType
from selenium import webdriver

from utilities import ReadConfigurations


@pytest.fixture()
def log_on_failure(request):
    """
        Fixture that runs after each test and attaches a screenshot
        to the Allure report if the test fails.

        Purpose:
        Provides automatic failure diagnostics without requiring
        screenshot logic inside test files.
    """
    yield
    # Access test result information after execution
    item = request.node
    # If the test failed during execution phase, capture screenshot
    if item.rep_call.failed:
        allure.attach(driver.get_screenshot_as_png(), name="failed_test", attachment_type=AttachmentType.PNG)

@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    """
        Pytest hook that intercepts test execution results.

        This hook allows fixtures (like log_on_failure) to determine
        whether a test passed or failed by attaching result status
        attributes (rep_setup, rep_call, rep_teardown) to test items.
    """
    outcome = yield
    rep = outcome.get_result()
    # Store test result status for each phase
    setattr(item, "rep_" + rep.when, rep)
    return rep

@pytest.fixture()
def setup_and_teardown(request):
    """
        Centralized test environment setup and teardown fixture.

        Responsibilities:
        - reads browser configuration from config file
        - initializes WebDriver
        - opens application URL
        - attaches driver to test class instance
        - quits driver after test completes

        This fixture ensures that:
        - tests remain clean
        - driver logic is reusable
        - environment setup is centralized
    """
    # Read browser name from configuration file
    browser = ReadConfigurations.read_configuration("basic info", "browser")
    # Driver defined before conditional assignment
    global driver
    driver = None
    # Initialize WebDriver based on config value
    if browser.__eq__("chrome"):
        driver = webdriver.Chrome()
    elif browser.__eq__("firefox"):
        driver = webdriver.Firefox()
    elif browser.__eq__("edge"):
        driver = webdriver.Edge()
    else:
        print("Unsupported browser. Please choose 'chrome', 'firefox', or 'edge'.")
    # Standard browser setup
    driver.maximize_window()
    # Read application URL from configuration
    url = ReadConfigurations.read_configuration("basic info", "url")
    driver.get(url)
    # Inject driver into test class instance
    request.cls.driver = driver
    # Control passes to test execution here
    yield
    # Teardown phase: close browser after test finishes
    driver.quit()