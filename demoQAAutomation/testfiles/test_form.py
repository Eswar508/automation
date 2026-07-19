import pytest
import allure
from utils import exe
from utils.test_cases import Test_cases
@allure.epic("positive testing")
@pytest.mark.parametrize("data",Test_cases.positive_testing())
def test_Positive_Field(data,form):
    exe.exeTest(form,data,'all')
@allure.epic("form filling")
@allure.story("Email Field Test")
@pytest.mark.parametrize("data",Test_cases.email_field())
def test_Email_Field(data,form):
    exe.exeTest(form,data,'userEmail')
@allure.epic("form filling")
@allure.story("Mobile Field test")
@pytest.mark.parametrize("data",Test_cases.mobile_no_field())
def test_Mobile_Field(data,form):
    exe.exeTest(form,data,'userNumber')
@allure.epic("form filling")
@allure.story("Date Field Test")
@pytest.mark.parametrize("data",Test_cases.date_field())
def test_Date_Field(data,form):
    exe.exeTest(form,data,'dob')
@allure.epic("form filling")
@allure.story("Name Field Test")
@pytest.mark.parametrize("data",Test_cases.name_field())
def test_Name_Field(data,form):
    exe.exeTest(form,data,'firstName')
@allure.epic("form filling")
@allure.story("Hobby Field Test")
@pytest.mark.parametrize("data",Test_cases.hobby_field())
def test_Hobby_Field(data,form):
    i=data['data']['hobbies'][0] if data['data']['hobbies'] else 1
    Test_Field=f"hobbies-checkbox-{i}"
    exe.exeTest(form,data,Test_Field)
@allure.epic("form filling")
@allure.story("Address Field Test")
@pytest.mark.parametrize("data",Test_cases.address_field())
def test_Address_Field(data,form):
    exe.exeTest(form,data,"currentAddress")