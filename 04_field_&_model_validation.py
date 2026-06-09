from pydantic import BaseModel, Field, field_validator, model_validator

class Register(BaseModel):
    username:str = Field(..., min_length=8)
    password:str
    re_password:str
    mobile:int

    @field_validator("mobile") ## This decorator is used to validate the mobile field in the Register model.
    def validate_mobile(cls, value):
        if len(str(value)) != 10:
            raise ValueError("Mobile number should be 10 digits long")
        
        if str(value)[0] not in ['7', '8', '9']:
            raise ValueError("Mobile number should start with 7, 8, or 9")
        
        return value

    @model_validator(mode='after')  ## Validate at model level after field validation.
    def validate_password(self):
        if self.password != self.re_password:
            raise ValueError("Passwords do not match")

        if len(self.password) < 8:
            raise ValueError("Password should be at least 8 characters long")

        return self

new_register = Register(username="harshitsingh", password="password123", re_password="password123", mobile=8234567890)
print(new_register)
## Output: password - Passwords do not match [type=value_error, input_value='password123', input_type=str]


## ---------------------------------------------------------- ##
class Events(BaseModel):
    name: str
    start_date: int
    end_date: int

    @model_validator(mode='after') ## Validate at model level after field validation.  
    def validate_date(self):   
        if self.start_date > self.end_date:
            raise ValueError("Start date must be before end date")
            return self

event = Events(name="Birthday Party", start_date=20, end_date=21)
print(event)
## Output: Events(name='Birthday Party', start_date=20, end_date=21)