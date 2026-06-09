# 🛡️ Learn Pydantic v2 — Complete Revision Guide

> A chapter-wise Pydantic v2 reference guide with concise definitions and code examples for quick revision.

---

## 📑 Table of Contents <a id="Table-of-Contents"></a>

| #   | Topic                                                                                                          | Key Concepts                                                    |
| --- | -------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------- |
| 0   | [What is Pydantic & Setup](#chapter-0--what-is-pydantic--setup)                                               | Pydantic v2, installation, v1 vs v2, core concepts              |
| 1   | [Function Validation — `@validate_call`](#chapter-1--function-validation--validate_call)                      | `@validate_call`, `StrictInt`, `PositiveInt`, type coercion     |
| 2   | [Class-Based Validation — `BaseModel`](#chapter-2--class-based-validation--basemodel)                         | `BaseModel`, type hints, `Literal`, `Optional`, nested models   |
| 3   | [Field Constraints — `Field()`](#chapter-3--field-constraints--field)                                         | `Field()`, `min_length`, `max_length`, `ge`, `le`, `...`       |
| 4   | [Custom Validators — `@field_validator` & `@model_validator`](#chapter-4--custom-validators--field_validator--model_validator) | `@field_validator`, `@model_validator`, `mode='after'`          |
| 5   | [Computed Fields — `@computed_field`](#chapter-5--computed-fields--computed_field)                             | `@computed_field`, `@property`, derived values                  |
| 6   | [Annotated Types — `Annotated[...]`](#chapter-6--annotated-types--annotated)                                  | `Annotated`, reusable constraints, `typing` module              |
| 7   | [Serialization & Deserialization](#chapter-7--serialization--deserialization)                                  | `model_dump()`, `model_dump_json()`, `model_validate()`        |
| 8   | [Settings Management — `pydantic-settings`](#chapter-8--settings-management--pydantic-settings)               | `BaseSettings`, `.env`, `SettingsConfigDict`                    |
| 9   | [Quick Cheat Sheet & Reference](#chapter-9--quick-cheat-sheet--reference)                                     | All imports, validators, Field options, serialization methods   |

---

## <a id="chapter-0--what-is-pydantic--setup"></a>Chapter 0 — What is Pydantic & Setup | [Back to Menu🔝](#Table-of-Contents)

### What is Pydantic?

**Pydantic** is a data validation and settings management library for Python. It uses Python **type hints** to validate data, serialize/deserialize objects, and enforce constraints — all with minimal boilerplate.

Key highlights:

- **Data validation** using Python type annotations
- **Automatic type coercion** — e.g., `"true"` → `True` for booleans
- **Rich error messages** — detailed validation errors with field names, types, and input values
- **Serialization / Deserialization** — convert models to/from dicts and JSON
- **High performance** — Pydantic v2 core is written in Rust (`pydantic-core`)

### Why Pydantic?

| Without Pydantic                      | With Pydantic                             |
| ------------------------------------- | ----------------------------------------- |
| Manual `if/else` checks everywhere    | Declarative validation via type hints     |
| No consistent error format            | Structured `ValidationError` with detail  |
| No serialization built-in             | `model_dump()`, `model_dump_json()`       |
| Boilerplate for settings loading      | `BaseSettings` loads `.env` automatically |
| Easy to miss edge cases               | Comprehensive validation out of the box   |

### Prerequisites

| Requirement | Command to check   |
| ----------- | ------------------ |
| Python 3.8+ | `python --version` |
| pip         | `pip --version`    |

### Installation

```bash
# Install Pydantic v2
pip install pydantic

# Install Pydantic Settings (for .env loading)
pip install pydantic-settings
```

### Verify Installation

```python
import pydantic
print(pydantic.__version__)
# Output: 2.x.x
```

### Pydantic v1 vs v2 — Key Differences

> ⚠️ Many tutorials and StackOverflow answers still use v1 syntax. Use this table to translate.

| Feature                | Pydantic v1 (Old)                  | Pydantic v2 (Current)                             |
| ---------------------- | ---------------------------------- | ------------------------------------------------- |
| Convert to dict        | `model.dict()`                     | `model.model_dump()`                              |
| Convert to JSON string | `model.json()`                     | `model.model_dump_json()`                         |
| Validate from dict     | `Model.parse_obj(data)`            | `Model.model_validate(data)`                      |
| Validate from JSON     | `Model.parse_raw(json_str)`        | `Model.model_validate_json(json_str)`             |
| Field validator        | `@validator("field")`              | `@field_validator("field")`                       |
| Root/model validator   | `@root_validator`                  | `@model_validator(mode='after')`                  |
| Schema generation      | `Model.schema()`                   | `Model.model_json_schema()`                       |
| Config class           | `class Config:`                    | `model_config = ConfigDict(...)`                  |
| ORM mode               | `class Config: orm_mode = True`    | `model_config = ConfigDict(from_attributes=True)` |
| Core engine            | Pure Python                        | Rust-based `pydantic-core` (much faster)          |

### Core Concepts Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                     Pydantic v2 Toolkit                         │
├──────────────────┬──────────────────────┬───────────────────────┤
│  Validation      │  Serialization       │  Configuration        │
│  ─────────────   │  ──────────────      │  ────────────────     │
│  BaseModel       │  model_dump()        │  BaseSettings         │
│  Field()         │  model_dump_json()   │  SettingsConfigDict   │
│  @validate_call  │  model_validate()    │  .env loading         │
│  @field_validator│ model_validate_json()│                       │
│  @model_validator│                      │                       │
│  @computed_field │                      │                       │
│  Annotated[...]  │                      │                       │
└──────────────────┴──────────────────────┴───────────────────────┘
```

### Project Structure

```
AI Projects/
├── 01_function_validation.py     # @validate_call, StrictInt, PositiveInt
├── 02_class_validation.py        # BaseModel, Literal, Optional, List
├── 03_field_validation.py        # Field() with constraints
├── 04_field_&_model_validation.py # @field_validator, @model_validator
├── 05_computed.py                # @computed_field, @property
├── 06_annotated.py               # Annotated[type, Field(...)]
├── 07_serialization.py           # model_dump(), model_validate()
├── 08_de_serialization.py        # model_dump(), model_validate()
├── 09_settings.py                # BaseSettings, .env loading
├── .env                          # Environment variables
├── FASTAPI_README.md             # FastAPI revision guide
└── PYDANTIC_README.md            # ← You are here
```

> **Key Takeaway:** Pydantic v2 validates data using type hints, serializes models with `model_dump()`, and manages settings with `BaseSettings`. It's Rust-powered and significantly faster than v1.

---

## <a id="chapter-1--function-validation--validate_call"></a>Chapter 1 — Function Validation — `@validate_call` | [Back to Menu🔝](#Table-of-Contents)

### What is `@validate_call`?

`@validate_call` is a decorator that validates the **arguments** of a regular Python function using type hints — just like how `BaseModel` validates class fields.

```python
from pydantic import validate_call

@validate_call
def add_numbers(a: int, b: int):
    return a + b
```

### How It Works

| Component        | Description                                                   |
| ---------------- | ------------------------------------------------------------- |
| `@validate_call` | Decorator — intercepts function calls and validates arguments |
| `a: int`         | Type hint — Pydantic validates and **coerces** input to `int` |
| Coercion         | `"5"` → `5` (string auto-converted to int)                    |

### Type Coercion — Automatic Conversion

By default, Pydantic **coerces** (converts) compatible types:

```python
@validate_call
def add_numbers(a: int, b: int):
    print(type(a))  # <class 'int'>
    print(type(b))  # <class 'int'>
    return a + b

# ✅ Works — strings "3" and "10" are coerced to int
result = add_numbers("3", "10")
print(result)  # 13

# ❌ Fails — "hello" cannot be converted to int
add_numbers("hello", 5)
# ValidationError: Input should be a valid integer, unable to parse string as an integer
```

### Strict Mode — `StrictInt`

If you want to **disable coercion** and accept only the exact type, use `StrictInt`:

```python
from pydantic import validate_call, StrictInt

@validate_call
def add_numbers(a: StrictInt, b: int):
    return a + b

# ✅ Works — both are actual int values
add_numbers(3, 10)  # 13

# ❌ Fails — "3" is a string, StrictInt rejects it
add_numbers("3", 10)
# ValidationError: Input should be a valid integer [type=int_type]
```

| Type        | Behavior                                       |
| ----------- | ---------------------------------------------- |
| `int`       | Accepts `int`, coerces `str`, `float` → `int`  |
| `StrictInt` | Accepts **only** `int` — no coercion at all    |

### Constrained Types — `PositiveInt`

Pydantic provides **constrained types** that add validation rules on top of the base type:

```python
from pydantic import validate_call, StrictInt, PositiveInt

@validate_call
def add_numbers(a: StrictInt, b: PositiveInt):
    return a + b

# ✅ Works — a is int, b is positive
add_numbers(3, 10)  # 13

# ❌ Fails — b must be positive
add_numbers(3, -5)
# ValidationError: Input should be greater than 0
```

### Common Constrained Types

| Type               | Constraint                | Example Valid | Example Invalid |
| ------------------ | ------------------------- | ------------- | --------------- |
| `PositiveInt`      | `> 0`                     | `1`, `100`    | `0`, `-5`       |
| `NegativeInt`      | `< 0`                     | `-1`, `-100`  | `0`, `5`        |
| `NonNegativeInt`   | `>= 0`                    | `0`, `5`      | `-1`            |
| `PositiveFloat`    | `> 0.0`                   | `0.1`, `3.14` | `0.0`, `-1.5`   |
| `StrictInt`        | Must be exact `int`       | `5`           | `"5"`, `5.0`    |
| `StrictStr`        | Must be exact `str`       | `"hello"`     | `123`, `True`   |
| `StrictBool`       | Must be exact `bool`      | `True`        | `1`, `"true"`   |

> **Key Takeaway:** `@validate_call` validates function arguments using type hints. By default, Pydantic coerces types (e.g., `"5"` → `5`). Use `StrictInt` to disable coercion. Use `PositiveInt` and other constrained types for value-level constraints.

---

## <a id="chapter-2--class-based-validation--basemodel"></a>Chapter 2 — Class-Based Validation — `BaseModel` | [Back to Menu🔝](#Table-of-Contents)

### What is `BaseModel`?

`BaseModel` is the foundation of Pydantic. You create a class that inherits from `BaseModel`, define fields with type hints, and Pydantic automatically validates data when you create an instance.

```python
from pydantic import BaseModel

class User(BaseModel):
    user_id: int
    name: str
    age: int
    is_active: bool
```

### How Validation Works

When you create an instance, Pydantic validates **every field** against its type hint:

```python
# ✅ Valid — all types match
user = User(user_id=1, name="John", age=21, is_active=True)
print(user)
# Output: user_id=1 name='John' age=21 is_active=True

# ✅ Valid — "true" string coerced to boolean True
user = User(user_id=1, name="John", age=21, is_active="true")
print(user)
# Output: user_id=1 name='John' age=21 is_active=True
```

### Validation Errors

```python
# ❌ Missing required field — is_active not provided
user = User(user_id=1, name="John", age=21)
# ValidationError: is_active - Field required

# ❌ Invalid type — "Hello" cannot be interpreted as boolean
user = User(user_id=1, name="John", age=21, is_active="Hello")
# ValidationError: is_active - Input should be a valid boolean, unable to interpret input
```

### Boolean Coercion Rules

| Input Value          | Coerced To | Valid? |
| -------------------- | ---------- | ------ |
| `True` / `False`     | `bool`     | ✅     |
| `"true"` / `"false"` | `bool`     | ✅     |
| `1` / `0`            | `bool`     | ✅     |
| `"yes"` / `"no"`     | `bool`     | ✅     |
| `"Hello"`            | —          | ❌     |
| `"random string"`    | —          | ❌     |

### Advanced Types — `List`, `Literal`, `Optional`

Pydantic works with Python's `typing` module for more complex validations:

```python
from pydantic import BaseModel, PositiveInt
from typing import List, Literal, Optional

class Orders(BaseModel):
    user_id: PositiveInt
    product_ids: List[int]
    payment_mode: Literal["Online", "Cash"]
    delivery_note: Optional[str] = None
```

| Field           | Type               | Description                                    |
| --------------- | ------------------ | ---------------------------------------------- |
| `user_id`       | `PositiveInt`      | Must be a positive integer (> 0)               |
| `product_ids`   | `List[int]`        | Must be a **list** of integers                 |
| `payment_mode`  | `Literal[...]`     | Must be exactly `"Online"` or `"Cash"`         |
| `delivery_note` | `Optional[str]`    | Can be `str` or `None`, defaults to `None`     |

### Validation Examples — `Orders`

```python
# ✅ Valid — all fields correct, delivery_note is optional
order = Orders(user_id=10, product_ids=[1, 22, 3], payment_mode="Cash", delivery_note="Notes....")
print(order)
# Output: user_id=10 product_ids=[1, 22, 3] payment_mode='Cash' delivery_note='Notes....'

# ❌ Invalid — payment_mode must be "Online" or "Cash"
order = Orders(user_id=10, product_ids=[1, 22, 3], payment_mode="COD")
# ValidationError: payment_mode - Input should be 'Online' or 'Cash'

# ❌ Invalid — product_ids must be a list, not a single int
order = Orders(user_id=10, product_ids=22, payment_mode="Cash")
# ValidationError: product_ids - Input should be a valid list

# ❌ Invalid — user_id is required
order = Orders(product_ids=[1, 22, 3], payment_mode="Cash")
# ValidationError: user_id - Field required
```

### Nested Models

Pydantic supports **nested models** — a model field that is itself another model:

```python
from pydantic import BaseModel

class Address(BaseModel):
    street: str
    city: str
    zip_code: str

class User(BaseModel):
    name: str
    age: int
    address: Address    # ← nested model

# ✅ Valid — address is validated as an Address model
user = User(
    name="Harshit",
    age=25,
    address={"street": "123 Main St", "city": "Delhi", "zip_code": "110001"}
)
print(user)
# Output: name='Harshit' age=25 address=Address(street='123 Main St', city='Delhi', zip_code='110001')

# ❌ Invalid — address.zip_code is missing
user = User(name="Harshit", age=25, address={"street": "123 Main St", "city": "Delhi"})
# ValidationError: address.zip_code - Field required
```

> Pydantic validates the nested model recursively — errors show the full path (e.g., `address.zip_code`).

### Required vs Optional Fields

| Pattern                       | Required? | Default Value |
| ----------------------------- | --------- | ------------- |
| `name: str`                   | ✅ Yes    | —             |
| `age: int = 0`                | ❌ No     | `0`           |
| `email: Optional[str] = None` | ❌ No     | `None`        |
| `role: str = "user"`          | ❌ No     | `"user"`      |

> **Key Takeaway:** Inherit from `BaseModel` and define fields with type hints. Pydantic auto-validates, coerces types, and raises `ValidationError` with detailed messages. Use `List`, `Literal`, `Optional` from `typing` for complex types. Nest models for structured data.

---

## <a id="chapter-3--field-constraints--field"></a>Chapter 3 — Field Constraints — `Field()` | [Back to Menu🔝](#Table-of-Contents)

### What is `Field()`?

`Field()` lets you add **constraints and metadata** to model fields — like minimum/maximum values, string length limits, descriptions, and default values.

```python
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
```

### What Does `...` (Ellipsis) Mean?

The `...` in `Field(...)` means the field is **required** — no default value.

| Syntax                         | Meaning             |
| ------------------------------ | ------------------- |
| `Field(...)`                   | Required — must be provided       |
| `Field(default="")`            | Optional — defaults to `""`       |
| `Field(default=0)`             | Optional — defaults to `0`        |
| `Field(default=None)`          | Optional — defaults to `None`     |

### Field Constraints Explained

| Field    | Constraint             | Rule                                  |
| -------- | ---------------------- | ------------------------------------- |
| `name`   | `min_length=6`         | String must be **at least 6** chars   |
| `name`   | `max_length=20`        | String must be **at most 20** chars   |
| `salary` | `ge=2500`              | Value must be **≥ 2500**              |
| `salary` | `le=10000`             | Value must be **≤ 10000**             |
| `email`  | `default=""`           | Optional — defaults to empty string   |

### Validation Examples

```python
# ❌ Invalid — name too short (5 < 6) AND salary too low (300 < 2500)
employee = Employee(name="Harsh", salary=300)
# ValidationError:
#   name - String should have at least 6 characters
#   salary - Input should be greater than or equal to 2500

# ✅ Valid — name is 7 chars, salary is within range
employee = Employee(name="Harshit", salary=3000)
print(employee)
# Output: name='Harshit' salary=3000 email=''
```

> Notice Pydantic reports **all** validation errors at once, not just the first one!

### All Numeric Constraints

| Constraint | Meaning                   | Example        |
| ---------- | ------------------------- | -------------- |
| `gt`       | Greater than (`>`)        | `Field(gt=0)`  |
| `ge`       | Greater than or equal (`≥`) | `Field(ge=18)` |
| `lt`       | Less than (`<`)           | `Field(lt=100)`|
| `le`       | Less than or equal (`≤`)  | `Field(le=65)` |
| `multiple_of` | Must be a multiple of  | `Field(multiple_of=5)` |

### All String Constraints

| Constraint   | Meaning                       | Example                 |
| ------------ | ----------------------------- | ----------------------- |
| `min_length` | Minimum string length         | `Field(min_length=3)`   |
| `max_length` | Maximum string length         | `Field(max_length=50)`  |
| `pattern`    | Must match a regex pattern    | `Field(pattern=r"^\d+$")` |

### Field Metadata (for Documentation)

| Parameter     | Purpose                                          |
| ------------- | ------------------------------------------------ |
| `description` | Human-readable description (shown in JSON Schema) |
| `title`       | Override the field name in the schema            |
| `examples`    | Example values for documentation                 |
| `alias`       | Alternative name for the field during parsing     |

> **Key Takeaway:** Use `Field()` to add constraints to model fields. `Field(...)` = required, `Field(default=x)` = optional. Use `ge`/`le` for numbers, `min_length`/`max_length` for strings. Pydantic reports **all** errors at once.

---

## <a id="chapter-4--custom-validators--field_validator--model_validator"></a>Chapter 4 — Custom Validators — `@field_validator` & `@model_validator` | [Back to Menu🔝](#Table-of-Contents)

### Why Custom Validators?

`Field()` handles simple constraints (min/max, length). But sometimes you need **custom logic** — like checking if a phone number starts with 7/8/9, or if two passwords match. That's where `@field_validator` and `@model_validator` come in.

### `@field_validator` — Validate a Single Field

`@field_validator` validates **one specific field** with custom logic. It runs after Pydantic's built-in type validation.

```python
from pydantic import BaseModel, Field, field_validator

class Register(BaseModel):
    username: str = Field(..., min_length=8)
    password: str
    re_password: str
    mobile: int

    @field_validator("mobile")
    def validate_mobile(cls, value):
        if len(str(value)) != 10:
            raise ValueError("Mobile number should be 10 digits long")

        if str(value)[0] not in ['7', '8', '9']:
            raise ValueError("Mobile number should start with 7, 8, or 9")

        return value
```

### How `@field_validator` Works

| Component                       | Description                                              |
| ------------------------------- | -------------------------------------------------------- |
| `@field_validator("mobile")`    | Decorator — targets the `mobile` field specifically      |
| `cls`                           | The class itself (it's a **classmethod** under the hood) |
| `value`                         | The value that was passed for `mobile`                   |
| `raise ValueError(...)`         | Rejects the value with a custom error message            |
| `return value`                  | **Must return** the value (or a modified version of it)  |

### `@field_validator` Examples

```python
# ✅ Valid — 10 digits, starts with 8
register = Register(username="harshitsingh", password="pass1234", re_password="pass1234", mobile=8234567890)
print(register)
# Output: username='harshitsingh' password='pass1234' re_password='pass1234' mobile=8234567890

# ❌ Invalid — only 7 digits
register = Register(username="harshitsingh", password="pass1234", re_password="pass1234", mobile=1234567)
# ValidationError: mobile - Value error, Mobile number should be 10 digits long

# ❌ Invalid — starts with 1 (not 7/8/9)
register = Register(username="harshitsingh", password="pass1234", re_password="pass1234", mobile=1234567890)
# ValidationError: mobile - Value error, Mobile number should start with 7, 8, or 9
```

---

### `@model_validator` — Validate Across Multiple Fields

`@model_validator` validates the **entire model** — useful when you need to compare two or more fields against each other.

```python
from pydantic import BaseModel, Field, field_validator, model_validator

class Register(BaseModel):
    username: str = Field(..., min_length=8)
    password: str
    re_password: str
    mobile: int

    @field_validator("mobile")
    def validate_mobile(cls, value):
        if len(str(value)) != 10:
            raise ValueError("Mobile number should be 10 digits long")
        if str(value)[0] not in ['7', '8', '9']:
            raise ValueError("Mobile number should start with 7, 8, or 9")
        return value

    @model_validator(mode='after')
    def validate_password(self):
        if self.password != self.re_password:
            raise ValueError("Passwords do not match")

        if len(self.password) < 8:
            raise ValueError("Password should be at least 8 characters long")

        return self
```

### How `@model_validator` Works

| Component                    | Description                                                  |
| ---------------------------- | ------------------------------------------------------------ |
| `@model_validator(mode='after')` | Runs **after** all field validations are complete         |
| `self`                       | The fully constructed model instance (not `cls`!)            |
| `self.password`              | Access any field on the model                                |
| `self.re_password`           | Compare multiple fields against each other                   |
| `return self`                | **Must return** the model instance                           |

### Validator Modes

| Mode       | `self` / `cls` | When It Runs                    | Use Case                          |
| ---------- | -------------- | ------------------------------- | --------------------------------- |
| `'before'` | `cls`          | Before any field validation     | Pre-process raw input data        |
| `'after'`  | `self`         | After all field validations pass | Cross-field validation            |

### `@model_validator` Example — Date Validation

```python
class Events(BaseModel):
    name: str
    start_date: int
    end_date: int

    @model_validator(mode='after')
    def validate_date(self):
        if self.start_date > self.end_date:
            raise ValueError("Start date must be before end date")
        return self

# ✅ Valid — start_date < end_date
event = Events(name="Birthday Party", start_date=20, end_date=21)
print(event)
# Output: name='Birthday Party' start_date=20 end_date=21

# ❌ Invalid — start_date > end_date
event = Events(name="Birthday Party", start_date=25, end_date=21)
# ValidationError: Value error, Start date must be before end date
```

### Validation Execution Order

```
Raw Input Data
      │
      ▼
  1. Type Validation (built-in)
      │   → int, str, bool checks
      ▼
  2. Field Constraints (Field())
      │   → min_length, ge, le checks
      ▼
  3. @field_validator
      │   → custom single-field logic
      ▼
  4. @model_validator(mode='after')
      │   → cross-field logic (password match, date range)
      ▼
  Valid Model Instance ✅
```

### `@field_validator` vs `@model_validator`

| Feature              | `@field_validator`          | `@model_validator`                   |
| -------------------- | --------------------------- | ------------------------------------ |
| **Scope**            | Single field                | Entire model                         |
| **Access**           | Only the field's value      | All fields via `self`                |
| **First argument**   | `cls` (classmethod)         | `self` (instance, in `after` mode)   |
| **Use case**         | Format checks, range checks | Cross-field comparisons              |
| **Must return**      | The validated value         | The model instance (`self`)          |

> **Key Takeaway:** Use `@field_validator("field_name")` for single-field custom logic. Use `@model_validator(mode='after')` for cross-field validation (comparing passwords, date ranges, etc.). Always `return value` or `return self`.

---

## <a id="chapter-5--computed-fields--computed_field"></a>Chapter 5 — Computed Fields — `@computed_field` | [Back to Menu🔝](#Table-of-Contents)

### What is `@computed_field`?

`@computed_field` creates a field whose value is **automatically calculated** from other fields. It's read-only and derived — you don't pass it when creating the model.

```python
from pydantic import BaseModel, computed_field

class CartItems(BaseModel):
    user_id: int
    product_id: int
    price: int
    quantity: int

    @computed_field
    @property
    def total_amount(self) -> int:
        return self.price * self.quantity
```

### How It Works

| Component          | Description                                                |
| ------------------ | ---------------------------------------------------------- |
| `@computed_field`  | Tells Pydantic this is a derived field (included in output) |
| `@property`        | Makes it a Python property (accessed like `self.total_amount`) |
| `-> int`           | **Required** — return type annotation for the computed field |
| `self.price * self.quantity` | Calculation using other fields                  |

> ⚠️ **Both decorators are required!** `@computed_field` goes on top, `@property` goes below it.

### Usage Example

```python
cart = CartItems(user_id=1, product_id=101, price=120, quantity=4)
print(cart)
# Output: user_id=1 product_id=101 price=120 quantity=4 total_amount=480

# Access the computed field
print(cart.total_amount)  # 480
```

### Key Properties of Computed Fields

| Property                         | Behavior                                        |
| -------------------------------- | ----------------------------------------------- |
| Included in `model_dump()`?      | ✅ Yes — appears in serialized output            |
| Included in `model_dump_json()`? | ✅ Yes — appears in JSON output                  |
| Can be set manually?             | ❌ No — it's read-only (calculated)              |
| Can be passed in constructor?    | ❌ No — only regular fields go in the constructor |
| Uses the function name?          | ✅ Yes — `def total_amount` → field `total_amount` |

### Computed Field in Serialization

```python
cart = CartItems(user_id=1, product_id=101, price=120, quantity=4)

print(cart.model_dump())
# Output: {'user_id': 1, 'product_id': 101, 'price': 120, 'quantity': 4, 'total_amount': 480}

print(cart.model_dump_json())
# Output: '{"user_id":1,"product_id":101,"price":120,"quantity":4,"total_amount":480}'
```

> **Key Takeaway:** Use `@computed_field` + `@property` to create auto-calculated fields. They appear in output but can't be set manually. The return type annotation (`-> int`) is required.

---

## <a id="chapter-6--annotated-types--annotated"></a>Chapter 6 — Annotated Types — `Annotated[...]` | [Back to Menu🔝](#Table-of-Contents)

### What is `Annotated`?

`Annotated` is a Python `typing` feature that lets you **attach metadata** (like validation rules) to a type hint. In Pydantic, it's an alternative way to apply `Field()` constraints.

### The Problem — Two Ways to Write the Same Thing

```python
from pydantic import BaseModel, Field

# Method 1: Field() as default value
class User1(BaseModel):
    name: str = Field(..., min_length=8)
    age: int = Field(..., ge=18)
```

```python
from pydantic import BaseModel, Field
from typing import Annotated

# Method 2: Annotated type (recommended in v2)
class User2(BaseModel):
    name: Annotated[str, Field(..., min_length=8)]
    age: Annotated[int, Field(..., ge=18)]
```

### Both Are Equivalent!

```python
user = User2(name="Harshit Singh", age=25)
print(user)
# Output: name='Harshit Singh' age=25

# ❌ Same validation rules apply
user = User2(name="Hi", age=10)
# ValidationError:
#   name - String should have at least 8 characters
#   age - Input should be greater than or equal to 18
```

### Why Use `Annotated`?

| Feature                  | `Field()` as default           | `Annotated[...]`                       |
| ------------------------ | ------------------------------ | -------------------------------------- |
| **Syntax**               | `name: str = Field(...)`       | `name: Annotated[str, Field(...)]`     |
| **Reusable?**            | ❌ No — inline only            | ✅ Yes — define once, reuse everywhere |
| **Default values**       | Can conflict with `Field()`    | Cleaner separation                     |
| **Pydantic v2 style**    | Legacy (still works)           | ✅ Recommended approach                |
| **Used in FastAPI**       | Common in v1 tutorials         | ✅ Preferred in FastAPI + Pydantic v2  |

### The Power of Reusability

The biggest advantage of `Annotated` is creating **reusable type aliases**:

```python
from typing import Annotated
from pydantic import BaseModel, Field

# Define reusable constrained types
Username = Annotated[str, Field(min_length=3, max_length=20)]
Age = Annotated[int, Field(ge=0, le=150)]
Email = Annotated[str, Field(pattern=r'^[\w\.-]+@[\w\.-]+\.\w+$')]

# Use them across multiple models — no duplication!
class User(BaseModel):
    name: Username
    age: Age
    email: Email

class Admin(BaseModel):
    name: Username      # ← same rules, zero duplication
    age: Age
    email: Email
    access_level: int
```

### `Annotated` Syntax Breakdown

```python
Annotated[str, Field(min_length=8)]
    │       │       │
    │       │       └── Metadata: Pydantic Field constraints
    │       └── Base type: str
    └── Annotated wrapper from typing
```

> **Key Takeaway:** `Annotated[type, Field(...)]` is the Pydantic v2 recommended way to attach constraints. It keeps type hints and validation separate, and enables reusable type aliases.

---

## <a id="chapter-7--serialization--deserialization"></a>Chapter 7 — Serialization & Deserialization | [Back to Menu🔝](#Table-of-Contents)

### What is Serialization & Deserialization?

| Direction          | Process               | Description                              |
| ------------------ | --------------------- | ---------------------------------------- |
| **Serialization**  | Model → Data          | Convert a Pydantic model to dict or JSON |
| **Deserialization** | Data → Model         | Convert a dict or JSON to a Pydantic model |

```
          Serialization (Model → Data)
Python Model ────────────────────────→ dict / JSON
             ←────────────────────────
          Deserialization (Data → Model)
```

### Setup — The Model

```python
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
```

---

### Deserialization — Data → Model (Creating Instances)

There are two ways to create a model instance from a dictionary:

#### Method 1 — `**kwargs` Unpacking

```python
student = Students(**data)
print(student)
# Output: name='Harshit Singh' email='harshit.singh@example.com' age=20 branch='Computer Science' semester=5 address='123 Main Street'
```

| Syntax          | Description                                                   |
| --------------- | ------------------------------------------------------------- |
| `**data`        | Unpacks the dictionary as keyword arguments                   |
| Same as writing | `Students(name="Harshit Singh", email="...", age=20, ...)`    |

#### Method 2 — `model_validate()` (Recommended)

```python
student = Students.model_validate(data)
print(student)
# Output: name='Harshit Singh' email='harshit.singh@example.com' age=20 branch='Computer Science' semester=5 address='123 Main Street'
```

#### Method 3 — `model_validate_json()` (From JSON string)

```python
import json

json_string = json.dumps(data)  # Convert dict to JSON string
student = Students.model_validate_json(json_string)
print(student)
# Output: name='Harshit Singh' email='harshit.singh@example.com' ...
```

### Deserialization Methods Summary

| Method                          | Input Type   | Description                       |
| ------------------------------- | ------------ | --------------------------------- |
| `Model(**dict)`                 | `dict`       | Unpack dict as kwargs             |
| `Model.model_validate(dict)`   | `dict`       | Validate and create from dict     |
| `Model.model_validate_json(s)` | `str` (JSON) | Validate and create from JSON str |

---

### Serialization — Model → Data (Exporting Data)

#### `model_dump()` — Convert to Dictionary

```python
student = Students(**data)

print(student.model_dump())
# Output: {'name': 'Harshit Singh', 'email': 'harshit.singh@example.com', 'age': 20, 'branch': 'Computer Science', 'semester': 5, 'address': '123 Main Street'}
```

#### `model_dump_json()` — Convert to JSON String

```python
print(student.model_dump_json())
# Output: '{"name":"Harshit Singh","email":"harshit.singh@example.com","age":20,"branch":"Computer Science","semester":5,"address":"123 Main Street"}'
```

#### `model_dump()` with `include` / `exclude`

You can selectively include or exclude fields:

```python
# Only include specific fields
print(student.model_dump(include={"name", "email"}))
# Output: {'name': 'Harshit Singh', 'email': 'harshit.singh@example.com'}

# Exclude specific fields
print(student.model_dump(exclude={"address", "semester"}))
# Output: {'name': 'Harshit Singh', 'email': 'harshit.singh@example.com', 'age': 20, 'branch': 'Computer Science'}
```

#### `model_dump()` with `exclude_none` / `exclude_defaults`

```python
from pydantic import BaseModel
from typing import Optional

class Profile(BaseModel):
    name: str
    bio: Optional[str] = None
    role: str = "user"

profile = Profile(name="Harshit")

print(profile.model_dump())
# Output: {'name': 'Harshit', 'bio': None, 'role': 'user'}

print(profile.model_dump(exclude_none=True))
# Output: {'name': 'Harshit', 'role': 'user'}

print(profile.model_dump(exclude_defaults=True))
# Output: {'name': 'Harshit'}
```

### Serialization Methods Summary

| Method                          | Output Type | Description                        |
| ------------------------------- | ----------- | ---------------------------------- |
| `model.model_dump()`           | `dict`      | Convert to Python dictionary       |
| `model.model_dump_json()`      | `str`       | Convert to JSON string             |
| `model_dump(include={...})`    | `dict`      | Only include specified fields      |
| `model_dump(exclude={...})`    | `dict`      | Exclude specified fields           |
| `model_dump(exclude_none=True)` | `dict`     | Exclude fields that are `None`     |
| `model_dump(exclude_defaults=True)` | `dict` | Exclude fields with default values |

### The Complete Round-Trip

```
      dict / JSON                  Pydantic Model                  dict / JSON
          │                              │                              │
          │── model_validate(dict) ───→ │                              │
          │── model_validate_json(s) ─→ │                              │
          │── Model(**dict) ──────────→ │                              │
          │                              │── model_dump() ───────────→ │
          │                              │── model_dump_json() ──────→ │
          │                              │── model_dump(include) ────→ │
          │                              │── model_dump(exclude) ────→ │
```

> **Key Takeaway:** Deserialization: Use `model_validate()` (dict) or `model_validate_json()` (JSON string) to create models. Serialization: Use `model_dump()` (dict) or `model_dump_json()` (JSON). Use `include`/`exclude` to control which fields appear in output.

---

## <a id="chapter-8--settings-management--pydantic-settings"></a>Chapter 8 — Settings Management — `pydantic-settings` | [Back to Menu🔝](#Table-of-Contents)

### Why Settings Management?

**Environment variables** store configuration that changes between environments (dev, staging, production) — like API keys, database credentials, and secrets. `pydantic-settings` loads these into a **typed, validated** Python class.

### The `.env` File

A `.env` file stores key-value pairs:

```env
# .env
API_KEY = "akjnajksdnjaknsdkm"
DB_USERNAME = "admin"
DB_PASSWORD = "password123"
DB_HOST = "localhost"
```

> ⚠️ **Never commit `.env` to Git!** Add it to `.gitignore`.

### Installation

```bash
pip install pydantic-settings
```

### Creating a Settings Class

```python
# settings.py
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    API_KEY: str
    DB_USERNAME: str
    DB_PASSWORD: str
    DB_HOST: str

settings = Settings()
```

### How It Works

| Component                            | Description                                                   |
| ------------------------------------ | ------------------------------------------------------------- |
| `BaseSettings`                       | Base class that auto-loads env variables into fields          |
| `SettingsConfigDict(env_file=".env")` | Tells Pydantic to read from the `.env` file                  |
| `API_KEY: str`                       | Field name **must match** the env variable name exactly       |
| `settings = Settings()`              | Creates a singleton instance — use this everywhere            |

### Using Settings in Your App

```python
from settings import settings

print("API_KEY:", settings.API_KEY)
# Output: API_KEY: akjnajksdnjaknsdkm

print("DB_USERNAME:", settings.DB_USERNAME)
# Output: DB_USERNAME: admin

print("DB_PASSWORD:", settings.DB_PASSWORD)
# Output: DB_PASSWORD: password123

print("DB_HOST:", settings.DB_HOST)
# Output: DB_HOST: localhost
```

### ⚠️ Common Pitfall — Name Mismatch

The field name in `Settings` **must exactly match** the variable name in `.env`:

```python
# ❌ WRONG — .env has API_KEY but field says API_SECRET
class Settings(BaseSettings):
    API_SECRET: str          # Pydantic can't find this → ValidationError!

# ✅ CORRECT — names match exactly
class Settings(BaseSettings):
    API_KEY: str             # Matches .env → works!
```

### Settings Loading Priority

Pydantic Settings loads values from multiple sources, in this priority order:

| Priority | Source                      | Description                              |
| -------- | --------------------------- | ---------------------------------------- |
| 1 (High) | Constructor arguments       | `Settings(API_KEY="override")`           |
| 2        | Environment variables       | `export API_KEY="from_env"`              |
| 3        | `.env` file                 | `API_KEY = "from_dotenv"`                |
| 4 (Low)  | Default values in the class | `API_KEY: str = "fallback"`              |

### Advanced — `extra='ignore'`

If your `.env` file has variables that don't have a matching field, Pydantic will raise an error by default. Use `extra='ignore'` to skip them:

```python
class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra='ignore')

    API_KEY: str
    # Other .env variables like DB_USERNAME will be silently ignored
```

### `BaseSettings` vs `BaseModel`

| Feature              | `BaseModel`                    | `BaseSettings`                     |
| -------------------- | ------------------------------ | ---------------------------------- |
| **Library**          | `pydantic`                     | `pydantic-settings`                |
| **Purpose**          | Data validation                | Configuration / env loading        |
| **Data source**      | Constructor arguments only     | `.env`, env vars, constructor      |
| **Auto-loads .env?** | ❌ No                          | ✅ Yes                             |
| **Typical use**      | Request/response schemas       | App configuration, secrets         |

> **Key Takeaway:** Use `pydantic-settings` to load `.env` variables into a typed `Settings` class. Field names must **exactly match** env variable names. Install with `pip install pydantic-settings`. Use `extra='ignore'` to skip unmatched env vars.

---

## <a id="chapter-9--quick-cheat-sheet--reference"></a>Chapter 9 — Quick Cheat Sheet & Reference | [Back to Menu🔝](#Table-of-Contents)

### 📌 Key Imports

```python
from pydantic import BaseModel                       # Core model class
from pydantic import Field                           # Field constraints
from pydantic import field_validator                 # Single-field custom validation
from pydantic import model_validator                 # Cross-field model validation
from pydantic import computed_field                  # Auto-calculated fields
from pydantic import validate_call                   # Function argument validation
from pydantic import StrictInt, StrictStr, StrictBool # Strict types (no coercion)
from pydantic import PositiveInt, NegativeInt         # Constrained types
from typing import Annotated, List, Literal, Optional # Type hints
from pydantic_settings import BaseSettings, SettingsConfigDict  # Settings management
```

### 📌 `BaseModel` Quick Reference

| Feature                    | Code                                                    |
| -------------------------- | ------------------------------------------------------- |
| Create a model             | `class User(BaseModel):`                                |
| Required field             | `name: str`                                             |
| Optional field (default)   | `age: int = 0`                                          |
| Optional (nullable)        | `bio: Optional[str] = None`                             |
| List field                 | `tags: List[str]`                                       |
| Literal (enum-like)        | `role: Literal["admin", "user"]`                        |
| Nested model               | `address: Address`                                      |
| Convert to dict            | `model.model_dump()`                                    |
| Convert to JSON            | `model.model_dump_json()`                               |
| Create from dict           | `Model.model_validate(dict)`                            |
| Create from JSON           | `Model.model_validate_json(json_str)`                   |

### 📌 `Field()` Constraints

| Constraint     | Type    | Example                          |
| -------------- | ------- | -------------------------------- |
| `gt`           | Numeric | `Field(gt=0)` — greater than     |
| `ge`           | Numeric | `Field(ge=18)` — greater or equal |
| `lt`           | Numeric | `Field(lt=100)` — less than      |
| `le`           | Numeric | `Field(le=65)` — less or equal   |
| `multiple_of`  | Numeric | `Field(multiple_of=5)`           |
| `min_length`   | String  | `Field(min_length=3)`            |
| `max_length`   | String  | `Field(max_length=50)`           |
| `pattern`      | String  | `Field(pattern=r"^\d+$")`       |
| `...`          | Any     | `Field(...)` — required          |
| `default=x`   | Any     | `Field(default="")` — optional   |

### 📌 Validators Quick Reference

| Validator                          | Scope        | First Arg | Returns       | Use Case                     |
| ---------------------------------- | ------------ | --------- | ------------- | ---------------------------- |
| `@field_validator("field")`        | Single field | `cls`     | `value`       | Phone format, email checks   |
| `@model_validator(mode='before')`  | Whole model  | `cls`     | `data` (dict) | Pre-process raw input        |
| `@model_validator(mode='after')`   | Whole model  | `self`    | `self`        | Password match, date range   |
| `@computed_field` + `@property`    | Derived      | `self`    | computed value | Totals, full names           |

### 📌 Serialization Methods

| Method                                | Input → Output           | Description                   |
| ------------------------------------- | ------------------------ | ----------------------------- |
| `model.model_dump()`                  | Model → `dict`           | Convert to dictionary         |
| `model.model_dump_json()`             | Model → `str` (JSON)    | Convert to JSON string        |
| `model.model_dump(include={...})`     | Model → `dict` (partial) | Only specified fields         |
| `model.model_dump(exclude={...})`     | Model → `dict` (partial) | All except specified fields   |
| `model.model_dump(exclude_none=True)` | Model → `dict`           | Skip `None` values            |
| `Model.model_validate(dict)`          | `dict` → Model           | Create model from dict        |
| `Model.model_validate_json(str)`      | `str` → Model            | Create model from JSON string |

### 📌 Constrained & Strict Types

| Type             | Constraint                     |
| ---------------- | ------------------------------ |
| `PositiveInt`    | `int > 0`                      |
| `NegativeInt`    | `int < 0`                      |
| `NonNegativeInt` | `int >= 0`                     |
| `PositiveFloat`  | `float > 0`                    |
| `StrictInt`      | Must be exact `int` (no coercion) |
| `StrictStr`      | Must be exact `str`            |
| `StrictBool`     | Must be exact `bool`           |

### 📌 Pydantic v1 → v2 Migration

| v1 (Old)                   | v2 (Current)                          |
| -------------------------- | ------------------------------------- |
| `.dict()`                  | `.model_dump()`                       |
| `.json()`                  | `.model_dump_json()`                  |
| `.parse_obj()`             | `.model_validate()`                   |
| `.parse_raw()`             | `.model_validate_json()`              |
| `@validator`               | `@field_validator`                    |
| `@root_validator`          | `@model_validator`                    |
| `.schema()`                | `.model_json_schema()`                |
| `class Config:`            | `model_config = ConfigDict(...)`      |
| `orm_mode = True`          | `from_attributes = True`             |

### 📌 Common Patterns

```python
# 1. Reusable Annotated Types
Username = Annotated[str, Field(min_length=3, max_length=20)]
Age = Annotated[int, Field(ge=0, le=150)]

# 2. Settings from .env
class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra='ignore')
    API_KEY: str

# 3. Computed Fields
@computed_field
@property
def full_name(self) -> str:
    return f"{self.first_name} {self.last_name}"

# 4. Function Validation
@validate_call
def greet(name: str, age: PositiveInt) -> str:
    return f"Hello {name}, you are {age}"
```

---

> 💡 **Tip:** Bookmark this file and come back anytime for a quick revision before interviews or project work!

---

_Built with ❤️ while learning Pydantic v2_
