import allure
from pages.login_page import LoginPage

@allure.feature("Login")
@allure.story("Valid Login")
def test_valid_login(driver):
    with allure.step("Login with valid credentials"):
        login = LoginPage(driver)
        login.login("standard_user", "secret_sauce")

    with allure.step("Verify inventory page loaded"):
        assert "inventory" in driver.current_url