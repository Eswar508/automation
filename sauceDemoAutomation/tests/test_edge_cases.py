from pages.login_page import LoginPage
import time

def test_performance_user(driver):
    start = time.time()

    LoginPage(driver).login("performance_glitch_user", "secret_sauce")

    end = time.time()

    assert (end - start) > 2  # slow response expected


def test_problem_user_ui(driver):
    LoginPage(driver).login("problem_user", "secret_sauce")

    assert "inventory" in driver.current_url


def test_error_user(driver):
    LoginPage(driver).login("error_user", "secret_sauce")

    assert "inventory" in driver.current_url