import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

@allure.feature("Checkout")
@allure.story("Complete Order")
@allure.severity(allure.severity_level.CRITICAL)
def test_checkout_flow(driver):

    wait = WebDriverWait(driver, 10)

    with allure.step("Login to application"):
        LoginPage(driver).login("standard_user", "secret_sauce")

    with allure.step("Add product and go to cart"):
        inventory = InventoryPage(driver)
        inventory.add_first_item()
        inventory.go_to_cart()

    with allure.step("Click checkout button"):
        driver.find_element(By.ID, "checkout").click()

    with allure.step("Fill checkout form"):
        wait.until(EC.visibility_of_element_located((By.ID, "first-name"))).send_keys("Test")
        driver.find_element(By.ID, "last-name").send_keys("User")
        driver.find_element(By.ID, "postal-code").send_keys("12345")

    with allure.step("Submit checkout form"):
        driver.find_element(By.ID, "continue").click()

    with allure.step("Verify order overview page"):
        wait.until(EC.url_contains("checkout-step-two"))
        assert "checkout-step-two" in driver.current_url   
