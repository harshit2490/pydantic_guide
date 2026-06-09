from pydantic import BaseModel, computed_field

class CartItems(BaseModel):
    user_id: int
    product_id: int
    price: int
    quantity: int

    @computed_field  ## Used to define a computed field that calculates the total amount for the cart item based on the price and quantity.
    @property        ## Used to define a property method that calculates the total amount for the cart item.
    def total_amount(self) -> int: ## -> int - return integer value for total amount.
        return self.price * self.quantity


cart = CartItems(user_id=1, product_id=101, price=120, quantity=4)
print(cart)
## Output: CartItems(user_id=1, product_id=101, price=120, quantity=4, total_amount=480)
## total_amount is following same name convention as defined in function.