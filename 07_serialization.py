'''Serialization Defination: (Model ➔ Data)
- Serialization is the process of converting a Python object into a format that can be easily stored or transmitted, such as JSON or XML.
- Pydantic provides built-in support for serialization and deserialization of models, allowing you to easily convert your models to and from different formats.
- In this example, we will see how to serialize a Pydantic model to JSON and deserialize it back to a Python object.
'''

from pydantic import BaseModel

class Students(BaseModel):
    name: str
    email: str
    age: int
    branch: str
    semester: int
    address: str

data = {
    "name": "Harshit Singh",
    "email": "harshit.singh@example.com",
    "age": 20,
    "branch": "Computer Science",
    "semester": 5,
    "address": "123 Main Street"
}


student1 = Students(**data) # ** means kwargs, it allows us to unpack the dictionary and pass its key-value pairs as arguments to the Students model.
print("student1:", student1)
## Output: name='Harshit Singh' email='harshit.singh@example.com' age=20 branch='Computer Science' semester=5 address='123 Main Street'


student2 = Students.model_validate(data) # model_validate is a method provided by Pydantic that allows you to validate and create an instance of the Students model using the provided data.
print("student2:", student2)
## Output: name='Harshit Singh' email='harshit.singh@example.com' age=20 branch='Computer Science' semester=5 address='123 Main Street'


'''De-serialization Defination: (Data ➔ Model)
- De-serialization is the process of converting a serialized format (such as JSON or XML) back into a Python object.
- Pydantic provides built-in support for de-serialization of models, allowing you to easily convert your models from different formats back to Python objects.
- In this example, we will see how to de-serialize a JSON string back to a Pydantic model.
'''
print("student1 (as dict):", student1.model_dump()) # model_dump is a method provided by Pydantic that allows you to convert a Pydantic model instance into a dictionary format.
## Output: {'name': 'Harshit Singh', 'email': 'harshit.singh@example.com', 'age': 20, 'branch': 'Computer Science', 'semester': 5, 'address': '123 Main Street'}
