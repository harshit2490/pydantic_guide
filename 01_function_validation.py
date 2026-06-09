from pydantic import validate_call, StrictInt, PositiveInt

## validate_call acts as decorator to validate the arguments of a function
## It coerces the arguments to the type specified in the function signature
@validate_call
def add_numbers(a:StrictInt, b:PositiveInt):
    """
    This function takes two integers as arguments and returns their sum.
    The arguments are type-hinted and validated by the validate_call decorator.
    """
    print(type(a))
    print(type(b))
    return a + b

res = add_numbers(3, 10)
print(res)