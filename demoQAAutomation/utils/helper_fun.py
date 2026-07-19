from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure,pytest
from utils.save_data import logger
class waiter:
    def __init__(self,driver):
        self.wait = WebDriverWait(driver, 10)

    def get_it(self,locator):
        return self.wait.until(EC.presence_of_element_located(locator))
class Attach:
    @classmethod
    def Json(cls,name,message):
        logger().info(message)
        allure.attach(body=message,name=name,attachment_type=allure.attachment_type.JSON)
    @classmethod
    def JsonError(cls,name,message):
        logger().error(message)
        allure.attach(body=message,name=name,attachment_type=allure.attachment_type.JSON)
        pytest.skip
    @classmethod
    def Text(cls,name,message):
        logger().info(message)
        allure.attach(body=message,name=name,attachment_type=allure.attachment_type.TEXT)
    @classmethod
    def TextError(cls,name,message):
        logger().error(message)
        allure.attach(body=message,name=name,attachment_type=allure.attachment_type.TEXT)
        pytest.skip