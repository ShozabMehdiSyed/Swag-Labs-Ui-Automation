import allure
import pytest

from data_sources.data_manager import DataManager

# Steps used by more than one feature file live here
pytest_plugins = ["steps.common_steps"]


@pytest.fixture(scope="session")
def data():
    """Gives every test access to Excel / Database / Redis data."""
    return DataManager()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Attach a screenshot to the Allure report when a test fails."""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")
        if page:
            allure.attach(page.screenshot(), name="screenshot on failure",
                          attachment_type=allure.attachment_type.PNG)
