### Objective
Build a Python class to simulate a simple bank account system. You’ll implement methods to deposit money, withdraw money (with proper balance checks), and get the current balance. This project will help you understand object-oriented programming (OOP) in a fun and practical way.

#### What You’ll Learn
- Creating Python classes

- Working with instance variables and methods

- Conditional logic (like checking for sufficient balance)

- Exception handling (optional, for bonus!)

- Basic Git & GitHub usage (version control + showcasing your work)

#### Project Instructions
- **Step 1: Create a BankAccount class with the following:**
    - ` __init__` (self, owner, balance=0): Initializes account with owner's name and optional balance (default is 0)
    - deposit(self, amount): Adds amount to balance and prints confirmation
    - withdraw(self, amount): Checks if sufficient balance exists; deducts if possible or prints an error
    - get_balance(self): Prints the current balance

- **Step 2: Create a simple script to:**
    - Instantiate the class for a user (e.g., account = BankAccount("Alice", 1000))
    - Perform some deposits and withdrawals
    - Print the final balance

- **Step 3: Add some extra features**
    - Add error handling: e.g., prevent withdrawing negative amounts
    - Add transaction history
    - Add a method to print account summary

#### Example Output
```
account = BankAccount("Alice", 1000)
account.deposit(500) 
account.withdraw(200)
account.get_balance()
```
Output:

```
Deposited ₹500 
Withdrew ₹200 
Current balance: ₹1300
```
### Submission guidelines
1. **GitHub Submission:**
    - **Your Task:** Build a simple Python Bank Account system using classes and basic OOP.

    Include a screenshot of the terminal logs from a successful run.

    Push the entire project directory to GitHub.



2. **Screenshot Submission:**
    - If you encounter any issues or errors, you can upload a screenshot of the error in the image upload section.