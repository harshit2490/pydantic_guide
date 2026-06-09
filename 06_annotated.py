from pydantic import BaseModel, Field
from typing import Annotated

'''
Annotated Defination: 
- It is a type hinting feature in Python that allows you to add metadata to a type. 
- It is used to provide additional information about the type, such as validation rules or constraints. 
- In this example, we are using Annotated to define the name and age fields of the User2 model with specific validation rules.
'''
## This is normal way to define a model with field validation using Field class.
class User1(BaseModel):
    name: str = Field(..., min_length=8)
    age: int = Field(..., ge=18)


## This is another way to define a model with field validation using Annotated type hinting.
class User2(BaseModel):
    name: Annotated[str, Field(..., min_length=8)]
    age: Annotated[int, Field(..., ge=18)]

user2 = User2(name="Harshit Singh", age=25)
print(user2)