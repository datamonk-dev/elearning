# Python Testing: `unittest` and `pytest`



Python gives you **two fantastic tools** for writing tests:

*  `unittest` — is Python’s built-in testing module. It uses an object-oriented (class-based) approach.
*  `pytest` — a powerful, flexible third-party library

Whether you prefer a structured or relaxed style, we've got you covered. Let’s take this step by step, and by the end, you’ll be confidently writing tests like a pro!

---

## 🧠 Why Testing Matters (And Why Your Future Self Will Thank You)

Imagine you built a perfect calculator. You test the "add" function once, and it works great. Then weeks later, you add a new feature… and suddenly addition is broken. Oops!

Without tests, you might not notice until a user complains 😬
**With tests**, Python taps you on the shoulder and says: “Hey, something’s not right.”

Testing is like having a super-helpful friend who double-checks your work—**reliably, instantly, and without caffeine.**

---

## Testing with `unittest`: The Classy, Built-In Option

Think of each test class as a little classroom, focused on testing one topic. Inside, each method is a mini quiz!

### Basic Test with `unittest`

```python
import unittest

def add_numbers(a, b):
    return a + b

class TestAddNumbers(unittest.TestCase):
    def test_add_positive_numbers(self):
        self.assertEqual(add_numbers(2, 3), 5)

    def test_add_negative_numbers(self):
        self.assertEqual(add_numbers(-1, -1), -2)

    def test_add_zero(self):
        self.assertEqual(add_numbers(5, 0), 5)

if __name__ == '__main__':
    unittest.main()
```

Just run the file:

```bash
python test_calculator.py
```

`self.assertEqual(a, b)` checks if the two values match. If not, it politely yells at you with details!

---

##  Setup and Teardown: Clean Workspaces Every Time

Sometimes your tests need a little prep—maybe a file to read, or a temporary folder to work in. That’s where `setUp()` and `tearDown()` shine.

```python
import unittest
import tempfile
import os

class TestFileOperations(unittest.TestCase):
    def setUp(self):
        self.test_dir = tempfile.mkdtemp()
        self.test_file = os.path.join(self.test_dir, 'test.txt')
        with open(self.test_file, 'w') as f:
            f.write("Hello, testing world!")

    def tearDown(self):
        os.remove(self.test_file)
        os.rmdir(self.test_dir)

    def test_file_exists(self):
        self.assertTrue(os.path.exists(self.test_file))

    def test_file_content(self):
        with open(self.test_file, 'r') as f:
            content = f.read()
        self.assertEqual(content, "Hello, testing world!")
```

Think of `setUp()` and `tearDown()` as the cleaning crew before and after each test.

---

## Mocking with `unittest.mock`: Faking It for the Win

Need to test a function that calls an external API? You don’t want your tests waiting on real servers or burning through API limits. That’s where **mocking** comes in.

Mocking = creating pretend versions of things so you can test without real side effects.

```python
import unittest
from unittest.mock import patch, Mock
import requests

def get_user_data(user_id):
    return requests.get(f"https://api.example.com/users/{user_id}").json()

class TestGetUserData(unittest.TestCase):
    @patch('requests.get')
    def test_get_user_data_success(self, mock_get):
        mock_response = Mock()
        mock_response.json.return_value = {
            'id': 123, 'name': 'Test User', 'email': 'test@example.com'
        }
        mock_get.return_value = mock_response

        result = get_user_data(123)
        self.assertEqual(result['name'], 'Test User')
        mock_get.assert_called_once_with("https://api.example.com/users/123")
```

The `@patch` decorator swaps out the real API call for our friendly fake!

---

## Enter `pytest`: The Chill, Function-Based Alternative

Now meet `pytest`, the cool cousin of `unittest`. No classes, no inheritance—just plain old functions and simple `assert` statements.

### Install with uv:

```bash
uv add pytest
```

### Pytest Version of Calculator Test

```python
# test_calculator_pytest.py

def add_numbers(a, b):
    return a + b

def test_add_positive_numbers():
    assert add_numbers(2, 3) == 5

def test_add_negative_numbers():
    assert add_numbers(-1, -1) == -2

def test_add_zero():
    assert add_numbers(5, 0) == 5
```

Run with:

```bash
pytest test_calculator_pytest.py
```

It’s clean. It’s fast. 

---

## Fixtures: pytest’s Setup Magic

In `pytest`, we use **fixtures** to prep data or environments. It’s like handing your test a nicely prepared lunchbox before class.

```python
import pytest
import tempfile
import os

@pytest.fixture
def temp_file():
    test_dir = tempfile.mkdtemp()
    test_file = os.path.join(test_dir, 'test.txt')

    with open(test_file, 'w') as f:
        f.write("Hello, pytest world!")

    yield test_file

    os.remove(test_file)
    os.rmdir(test_dir)

def test_file_exists(temp_file):
    assert os.path.exists(temp_file)

def test_file_content(temp_file):
    with open(temp_file, 'r') as f:
        content = f.read()
    assert content == "Hello, pytest world!"
```

`yield` splits the setup and teardown. Before = setup, after = cleanup. Like magic—but grounded in Python.

---

## Real-World Testing: Where It All Comes Together

You’ll use testing in **every kind of project**:

*  **Web APIs** — Validate routes and responses
*  **Data Processing** — Check transformations and filters
*  **Business Logic** — Catch subtle edge cases
*  **Experimentation** — Try changes with confidence

And when you work with a team? Tests are **your love letters to future developers**, showing how everything is *supposed* to behave.

---

## unittest vs pytest: Which One Should I Use?

Here’s a handy cheat sheet:

| Situation                       | Use This   |
| ------------------------------- | ---------- |
| Built-in, object-oriented style | `unittest` |
| Flexibility, simplicity         | `pytest`   |
| Legacy codebase uses unittest   | `unittest` |
| Starting a brand new project    | `pytest`   |
| Need powerful plugin ecosystem  | `pytest`   |

 **Pro tip**: Learn both. They complement each other and the skills are transferable!

---

##  Your Testing Toolbox

* [unittest Docs](https://docs.python.org/3/library/unittest.html)
* [pytest Docs](https://docs.pytest.org/)
* [Real Python Testing Guide](https://realpython.com/python-testing/)

---
##  Try This Out: 

Here are some beginner-friendly mini-projects to sharpen your skills:

### 1. Simple Calculator Test Suite

* Create functions: `add`, `subtract`, `multiply`, `divide`
* Write tests for each using both `unittest` and `pytest`
* Handle division-by-zero gracefully

### 2. String Processor Challenge

* Write a function that:

  * Converts to lowercase
  * Trims spaces
  * Counts words
* Test each part separately

###  3. Mock a Weather API

* Simulate an API call using `unittest.mock`
* Test both success and error cases

###  4. pytest Fixture Practice

* Set up temp files using a fixture
* Test file creation, reading, and cleanup

###  5. Test-Driven Development (TDD)

* Write tests first for a To-Do List class
* Then build the class to pass the tests
* Include: add task, mark complete, list remaining
---