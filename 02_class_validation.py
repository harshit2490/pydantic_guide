from pydantic import BaseModel

class User(BaseModel):
    user_id: int
    name: str
    age: int
    is_active: bool

user_1 = User(user_id=1, name="John", age=21)
print(user_1)
## Output: ValidationError - is_active is missing

user_2 = User(user_id=1, name="John", age=21, is_active="Hello")
print(user_2)
## Output: ValidationError - is_active Input should be a valid boolean, unable to interpret input

user_3 = User(user_id=1, name="John", age=21, is_active="true") 
print(user_3)
## Output: User(user_id=1, name='John', age=21, is_active=True)
## is_active - "true" string converted to boolean

user_4 = User(user_id=1, name="John", age=21, is_active=True) 
print(user_4)
## Output: User(user_id=1, name='John', age=21, is_active=True)



## ---------------------------------------------------------- ##
from pydantic import BaseModel, PositiveInt
from typing import List, Literal, Optional

class Orders(BaseModel):
    user_id: PositiveInt
    product_ids: List[int]
    payment_mode: Literal["Online", "Cash"]
    delivery_note: Optional[str] = None

order_1 = Orders(user_id=10, product_ids=[1, 22, 3], payment_mode="COD" )
print(order_1)
# ## Output: Error - payment_mode - Input should be 'Online' or 'Cash'

order_2 = Orders(user_id=10, product_ids=22, payment_mode="Cash" )
print(order_2)
# ## Output: Error - product_ids - Input should be a valid list

order_3 = Orders(product_ids=[1, 22, 3], payment_mode="Cash", delivery_note="Notes...." )
print(order_3)
## Output: validation error for Orders user_id Field required

order_4 = Orders(user_id=10, product_ids=[1, 22, 3], payment_mode="Cash", delivery_note="Notes...." )
print(order_4)
## Output: Orders(user_id=10, product_ids=[1, 22, 3], payment_mode='Cash', delivery_note='Notes....')