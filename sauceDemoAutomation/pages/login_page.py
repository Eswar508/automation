from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):

    def login(self, username, password):
        self.send_keys(By.ID, "user-name", username)
        self.send_keys(By.ID, "password", password)
        self.click(By.ID, "login-button")