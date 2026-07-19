from selenium import webdriver
from pages.form_pg import form_pg
import pytest
from utils.save_data import *
from utils.helper_fun import Attach
@pytest.fixture(scope="session")
def form():
    driver=webdriver.Chrome()
    driver.get("https://demoqa.com/automation-practice-form")
    form=form_pg(driver)
    yield form
    driver.quit()
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    logger().info(f"&&&{dir(report)}&&&&")

    if report.when == "call" and report.failed:
        if "form" in item.funcargs:
            driver = item.funcargs["form"].driver

            save_screenshots(driver)

            Attach.TextError(
                "error occured",
                report.longrepr.reprcrash.message
            )