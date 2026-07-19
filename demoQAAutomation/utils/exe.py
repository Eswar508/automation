import allure,json
from utils.save_data import logger
from utils.helper_fun import Attach
def exeTest(form,data,testField):
    allure.title(data["scenario"])
    logger().info(f"___{data["scenario"]}___")
    Attach.Json(message=json.dumps(data['data']),name=data["scenario"])
    with allure.step(f"fill the form"):
        form.fill_it(data['data'])
        Attach.Json(name="filled up",message="filled form and submitted")
    with allure.step("validating the submition"):
        status=form.field_status(testField) if testField!='dob' else form.dob_status(data['data']['dateOfBirthInput'])
        Attach.Text(message=f"tested {testField} fields",name="testing field")
        Attach.Text(message=f"expected test result to be {data['status']}",name="testing field")
    with allure.step(f"comparing expected and obtained testField"):
        result=status==data['status']
        assert result
    logger().info(f"__completed {data['scenario']}__")
