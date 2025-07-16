###  Python Testing Capstone Project



Build a mini project (or choose from a list) and write **complete tests** for it using both `unittest` and `pytest`.

Students will:

* Create a working Python project (real functionality, not a toy script)
* Write tests for core features
* Practice mocking, setup/teardown, and fixtures
* Run and debug tests with confidence

---

**Choose Your Own Adventure**

You can either:

**Come up with your own project idea**

*(Just make sure it has at least 3–5 functions worth testing!)*
OR

**Pick from one of these 10 Unique Capstone Project Ideas:**

---
 ### 10 Unique Project Ideas for Python Testing

1.  **Smart Calculator**

A command-line calculator that supports not just basic math, but also:

* Trigonometric functions
* Square roots and powers
* Memory/history feature

>  *Test input validation, edge cases like division by zero, memory recall.*

---

2. **Personal Library Manager**

A mini system to:

* Add books with title, author, and year
* Search by keyword
* Mark as read/unread

> *Test CRUD operations, search results, case insensitivity.*

---

3. **Shopping Cart Backend**

Create a cart where you can:

* Add/remove items
* Track total price and quantity
* Apply discounts and taxes

> *Test pricing logic, discount application, empty cart behavior.*

---

4. **Playlist Manager**

Manage a playlist:

* Add/remove songs
* Play next, previous, shuffle
* Export playlist to file

> *Test file I/O, order preservation, shuffle randomness (mock random!).*

---

5. **Text Cleaner Utility**

A tool to:

* Remove HTML tags
* Normalize whitespace
=* Fix encoding issues

> *Test different text scenarios, file inputs, unicode edge cases.*

---
6. **Weather Reporter (Mocked API)**

A CLI app that "fetches" weather data for a city (mock API calls):

* Today’s weather
* Weekly forecast
* Alerts

> *Mock external calls, test fallback behaviors, missing fields.*

---

7. **Markdown to HTML Converter**

Build a converter that:

* Turns markdown files into HTML
* Handles headers, lists, bold, italic

> *Test formatting edge cases, special characters, output correctness.*

---

8. **Pomodoro Timer App**

A timer with:

* Custom work/break intervals
* Notifications (mock)
* Logs of past sessions

> *Test timing logic, input ranges, mock time and notifications.*

---

9. **Goal Tracker**

Track goals and progress:

* Add/edit/delete goals
* Mark progress over time
* Export summary

> *Test calculations, time-based logic, status changes.*

---

10. **Unit Converter CLI**

Convert between:

* Temperature (C/F/K)
* Length (miles/km)
* Weight (kg/lb)

> *Test conversion accuracy, invalid input handling, rounding precision.*

---

### Project Requirements

1. **Working Project Code**
   A Python file or module with core features implemented.

2. **Tests with `unittest`**

   * At least **5 meaningful test cases**
   * Use `setUp` and `tearDown` if applicable
   * Use `unittest.mock` where needed

3. **Tests with `pytest`**

   * Use `assert`-based functions
   * Include **fixtures** for reusable setup
   * At least 5 tests again (can overlap with unittest)

4. **README**

   * Describe what the project does
   * How to run the app and tests
   * (Optional) Reflection on what was learned

---

### Bonus Challenges

*  Turn your project into a Python package
*  Try Test-Driven Development (TDD)
*  Write parameterized tests with `pytest.mark.parametrize`
*  Use `pytest-benchmark` to test performance

---

### Test Example Snippets (Template)

```python
# project_code.py
def convert_c_to_f(celsius):
    return (celsius * 9/5) + 32

# test_convert_unittest.py
import unittest
from project_code import convert_c_to_f

class TestTemperature(unittest.TestCase):
    def test_freezing_point(self):
        self.assertEqual(convert_c_to_f(0), 32)

# test_convert_pytest.py
from project_code import convert_c_to_f

def test_boiling_point():
    assert convert_c_to_f(100) == 212
```
> Remember, this is **your capstone**—a chance to shine and prove to yourself how far you’ve come. Focus on writing clean, meaningful tests. Even if the project is simple, great testing shows *real software craftsmanship*.



### Submission guidelines

1. **GitHub Submission:**
  - Create a subdirectory under the `datamonk-internship_projects` named `python_backend` on your GitHub account.
  - Push your code files.
  - Add your markdown or text files containing your answers to the appropriate subdirectory with the project name.
  - Push all these screenshots with the md or text file of your answer.
  - Push all changes to your GitHub repository.

2. **Screenshot Submission:**
  - If you encounter any issues or errors, you can upload a screenshot of the error in the image upload section.