from pydantic import BaseModel, Field

class Employee(BaseModel):
    name: str = Field(
        ...,
        min_length=6,
        max_length=20,
        description="Employee Name" 
    )
    salary: int = Field(
        ...,
        ge=2500,
        le=10000,
        description="Employee Salary"
    )
    email: str = Field(
        default="",
        description="Employee Email"
    )

employee_1 = Employee(name="Harsh", salary=300)
print(employee_1)
# Output:
#     name - String should have at least 6 characters [type=string_too_short, input_value='Harsh', input_type=str]
#     salary - Input should be greater than or equal to 2500 [type=greater_than_equal, input_value=300, input_type=int] 


employee_2 = Employee(name="Harshit", salary=3000)
print(employee_2)
## Output:
## employee_2(name='Harshit', salary=3000, email='')