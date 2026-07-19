import utils.fill as filler
from utils.helper_fun import waiter,Attach
import utils.pairs as pair
from selenium.webdriver.common.by import By
import allure
class form_pg:
    def __init__(self,driver):
        self.driver=driver
        self.get_element=waiter(driver).get_it
    def fill_it(self,data):
        self.driver.refresh()
        #returns the pairs of element and corresponding values that to be injected into the element
        with allure.step("forming element_value pairs"):
            try:pairs=pair.element_value_pairs(self.get_element,data)
            except Exception as e:
                Attach.TextError(name="error message",message=f"failed to form pairs {e}")
        #takes those pairs and fill the form accordingly
        with allure.step("takeing those pairs and filling the form accordingly"):
            try:filler.filler(self.driver,pairs)
            except Exception as e:
                Attach.TextError(name="error message",message=f"failed to fill form {e}")
        #finally submit the form and check is it passed
        with allure.step("submiting the filled form"): 
            try:self.get_element((By.ID,"submit")).click()
            except Exception as e:
                Attach.TextError(name="error message",message=f"failed to fill form {e}")
    def field_status(self,field):
        if field=="all":
            return False if self.driver.find_elements(By.CSS_SELECTOR,'input:invalid') else True
        return self.get_element((By.ID,field)).get_property('validity')['valid']
    def dob_status(self,value):
        if self.field_status('dateOfBirthInput'):
            Ev=self.get_element((By.ID,'dateOfBirthInput'))
            return Ev.get_attribute('value')==value
        return False
            
