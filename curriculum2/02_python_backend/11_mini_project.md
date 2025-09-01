## Python OOP Project — Banking System with Inheritance & Polymorphism

### Objective

Create a Python program that simulates a simple **banking system** with two versions of a bank class:

1. **Base class** for basic banking features
2. **Derived class** with extended features

You **must** use:
- **Instance methods**
- **Class methods**
- **Static methods**
- **Inheritance**
- **Polymorphism** (method overriding)
- `super()` for calling parent methods
---

### Requirements

#### Create `Bank_v1` class
* **Class attributes**:

  - Bank name
  - Rate of interest
  - Branch name
* **Instance attributes** (set via `__init__`):

  - Customer name
  - Customer age
  - Account number
  - Balance
* **Methods**:

  - `deposit(amount)` → adds money to balance
  - `customer_det()` → Prints customer details
  - `bank_det()` (class method) → Prints bank details
  - `withdraw()` → Asks for withdrawal amount and updates balance
  - `get_int_value()` (static method) → Gets integer input from user
---

#### Create `Bank_v2` class
* **Inherit** from `Bank_v1`
* Add:

  - New **branch name**
  - Bank mobile number
  - Customer PIN (extra parameter in `__init__`)
* **Override**:

  - `customer_det()` → Call parent’s version, then also print PIN
  - `bank_det()` → Call parent’s version, then also print bank mobile number
  - `withdraw()` → Ask for PIN, if correct → call parent’s withdraw method, else → print "Invalid Pin"
---

#### Demonstration
* Create **one object** of `Bank_v2`
* Call:

  - `customer_det()`
  - `bank_det()`
  - `withdraw()`
---

### Hints
- Use `@classmethod` for class-wide details
- Use `@staticmethod` for input utilities
- Use `super()` to avoid rewriting the same code
- Override methods to demonstrate polymorphism
---

### Example Run (Expected Flow)

```
Enter amount: 500
Success
Current balance is 29500
# same for the deposit too
```

Or, if PIN is wrong:

```
Invalid Pin
```
---

### Submission guidelines
1. **GitHub Submission:**
    - **Your Task:** Build a simple Python Bank Account system using classes and basic OOP.
    - Include a screenshot of the terminal logs from a successful run.
    - Push the entire project directory to GitHub.



2. **Screenshot Submission:**
    - If you encounter any issues or errors, you can upload a screenshot of the error in the image upload section.