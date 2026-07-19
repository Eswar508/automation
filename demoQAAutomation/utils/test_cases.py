import json
def data_loader(path):
    with open(path) as f:
        return json.load(f)
class Test_cases:
    @classmethod
    def address_field(cls):
        return data_loader("storage/address_field.json")
    @classmethod
    def date_field(cls):
        return data_loader("storage/date_field.json")
    @classmethod
    def email_field(cls):
        return data_loader("storage/email_field.json")
    @classmethod
    def hobby_field(cls):
        return data_loader("storage/hobby_field.json")
    @classmethod
    def mobile_no_field(cls):
        return data_loader("storage/mobile_no_field.json")
    @classmethod
    def name_field(cls):
        return data_loader("storage/name_field.json")
    @classmethod
    def positive_testing(cls):
        return data_loader("storage/positive_testing.json")
print(Test_cases.positive_testing())
