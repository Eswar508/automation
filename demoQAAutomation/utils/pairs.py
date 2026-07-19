from selenium.webdriver.common.by import By
def element_value_pairs(wait,data):
    d=list(data.values())
    values=d[:6]
    elements=[
    wait((By.ID, "firstName")),
    wait((By.ID, "lastName")),
    wait((By.ID, "userEmail")),
    wait((By.ID,f"gender-radio-{data['gender']}")),
    wait((By.ID, "userNumber")),
    wait((By.ID, "dateOfBirthInput"))]
    #as of now both values and elements contains 6 items
    subject=wait((By.ID, "subjectsInput"))
    for i in d[6]:
        elements.append(subject)
        values.append(i)
    #added 7th one subjects into elements and values 
    for i in data['hobbies']:
        elements.append(wait((By.ID, f"hobbies-checkbox-{i}")))
        values.append(i)
    #added 8th one hobbies into elements and values
    elements.append(wait((By.ID, "currentAddress")))
    elements.append(wait((By.ID, "react-select-3-input")))
    elements.append(wait((By.ID, "react-select-4-input")))
    for v in d[8:]:
        values.append(v)
    #added remaining elements and values from 9th one to last
    return zip(elements,values)
"""firstName")),
"lastName")),
"userEmail")),
"gender-radio-1")),
"userNumber")),
"dateOfBirthInput")),
"subjectsInput")),
"hobbies-checkbox-1")),
"currentAddress")),
"react-select-3-input")),
"react-select-4-input")),"""