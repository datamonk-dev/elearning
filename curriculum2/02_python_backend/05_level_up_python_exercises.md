# Leveling Up Your Python: Techniques, Exercises & Real-World Use
So you've got the Python basics down — maybe a few print() statements here and there, a couple of loops, and some if-else logic? That's awesome!

Now you’re ready to level up and start building things like a real software engineer.

But wait! Before you run off to build the next big app, let’s talk about how you can structure your code better using Python’s powerful tools like decorators, classes, patterns, and more.

Don't worry — we'll walk through it step by step, like learning how to ride a bike (with training wheels, at first!).

## Useful Techniques (You’ll Use These A Lot!)
### [Decorators](https://www.programiz.com/python-programming/decorator)
Ever wanted to wrap a function with extra behavior without touching its code? That’s what decorators do!
Use cases: logging, timing, caching, access control.

Real-world analogy? Think of it like putting a transparent sticker over a screen — you're enhancing it without changing the screen itself.
```python
def my_decorator(func):
    # This 'wrapper' adds extra behavior around 'func'
    def wrapper():
        print("Before the function runs")
        func()
        print("After the function runs")
    return wrapper

# This tells Python to apply 'my_decorator' to 'say_hello'
@my_decorator
def say_hello():
    print("Hello!")

say_hello()
```

### [Designing Classes](https://www.programiz.com/python-programming/decorator)
Classes are like blueprints. You can create objects (real things!) based on them.
Use cases: Bank accounts, users, orders — anything that has behavior and data.

Not sure where to start? Think of your daily life: Your phone, your email inbox, your shopping cart — they’re all objects!
```python
# Define the class
class Dog:
    def __init__(self, name):
        self.name = name

    def bark(self):
        print(f"{self.name} says: Woof!")

# Create an object (an instance of the class)
my_dog = Dog("Buddy")

my_dog.bark()
```
### [Dunder Methods (a.k.a. Magic Methods)](https://www.geeksforgeeks.org/dunder-magic-methods-python/)
These are methods with double underscores like __init__, __str__, __add__.

They help Python classes behave like built-ins.

Example: Want Vector(1,2) + Vector(3,4) to work? Use __add__.

Don’t be scared — the name just sounds spooky. Once you try them, they’re actually super friendly.

### [Object-Oriented Programming (OOP)](https://www.geeksforgeeks.org/python-oops-concepts/)
This is where Python really starts feeling powerful. You create objects that represent real things and have their own data and behavior.

Use cases: Any non-trivial app — games, web apps, banking systems — all rely on this.

Bonus: It makes your code cleaner, more modular, and easier to debug!

### [Design Patterns](https://www.geeksforgeeks.org/python-design-patterns/)
Design patterns are like battle-tested solutions to common software problems. They help you write better, scalable, and maintainable code.

- MVC (Model-View-Controller): Great for web apps.

- Factory Pattern: Useful when creating objects flexibly.

- Observer Pattern: Want your app to notify users of updates? This is for you!

- Singleton: Ensure only one instance exists (e.g. a Logger).

- Iterator: Loop through custom objects in a Pythonic way.

Don’t worry if the names sound a bit abstract now — they’ll make more sense when you apply them.

### [Metaprogramming](https://dev.to/karishmashukla/a-practical-guide-to-metaprogramming-in-python-691)
This is Python's mind-bending ability to modify itself at runtime — writing code that manipulates other code.

It sounds complex, but even @decorators are metaprogramming!

Use cases: ORM systems, frameworks like Django or FastAPI rely heavily on this.

## Practice Makes Pythonic: Exercises You’ll Love
Learning isn’t just reading — it’s doing! Try building these on your own. If you get stuck, that's okay. That’s where the real learning begins.

### Beginner Exercises
- Time It Decorator
Write a decorator to measure execution time of any function.

- Bank Account Class
With deposit(), withdraw(), and get_balance().

- Vector Class With + Overload
Let Vector(1,2) + Vector(2,1) return Vector(3,3).

- Singleton Logger Class
Only one logger instance throughout your app.

- Observer Pattern
Notify subscribers when a NewsAgency publishes news.

- Even Numbers Iterator
Custom iterator that yields even numbers up to a limit.


## Intermediate Exercises
- Build a mini DataFrame class (like Pandas Lite)

- Design a Tic Tac Toe game using classes

- Create a full Library management system

- Design an ATM Simulation

- Implement a Least Recently Used (LRU) Cache

- Expand your Bank System to multiple users and accounts

These are great for learning how to design full systems.

## Advanced Projects
Ready to challenge yourself?

- E-Commerce Platform

- Hotel Booking System

- Chess Game

- Event Management System

- Ride Sharing (like Uber)

- Social Media App

- Stock Trading System

Pro Tip: Check out the hands-on platform Codecrafters — great for real-world style exercises!
(Free for 7 days)

Another solid reference:
[I Can Help!](https://chatgpt.com/share/67c997f5-4810-8009-b583-2069621025dd)

## Environments Matter — A Lot!
Here’s something many beginners miss: Your code doesn’t run in a vacuum.

Whether your code works — or doesn’t — depends on a lot of things:

- Which OS are you on? (Windows, Linux, macOS)

- What processor? (Intel, AMD, ARM)

- Which Python version? (3.8 vs 3.12 can be very different!)

- What packages and versions are installed?

Even things like system memory, internet speed, or terminal behavior can vary.

## Why This Matters in Real Life
Let’s say your app works on your machine but not your teammate’s. Ugh.
To fix that, developers use tools like:

- [Virtual environments](https://fastapi.tiangolo.com/virtual-environments/#why-virtual-environments) (e.g. venv, pipenv) – so dependencies are isolated

- [Docker](https://www.geeksforgeeks.org/introduction-to-docker/) – to “package” your code and environment together

- [CI/CD](https://www.redhat.com/en/topics/devops/what-is-ci-cd#:~:text=CI%2FCD%2C%20which%20stands%20for,accelerate%20the%20software%20development%20lifecycle.)– to test and deploy code consistently

These tools help you write code that runs everywhere the same way. Pretty cool, right?

## Wrap Up: You’ve Got This!
This might feel like a lot — and that’s okay.

The goal isn’t to become a master of everything overnight. Instead:

- Tackle small problems.

- Explore new techniques.

- Get your hands dirty with code.

*Every expert you admire once Googled "how to create a class in Python". So keep going, keep experimenting, and most importantly — have fun with it!*

---

**Whenever you feel stuck, remember: Confusion is just the feeling of your brain growing.**

## Further Reading
- [Python Docs – Techniques & Standard Library](https://docs.python.org/3/library/)

- [Codecrafters Challenges](https://codecrafters.io/)


<!--
# Techniques
- decorators
- designing classes
- dunders
- Object oriented programming
- Design patterns i.e. MVC, Factory, Observer patterns, singleton, Iterator
- Metaprograming


## Exercises
### Beginner
- Build a timeit decorator for function which measures time for the function's execution.
- Design a Bank Account class with deposit, withdraw and get_balance function
- Implement Vector python class with overloading the '+' operator. e.g. Vector(1, 2) + Vector(2, 1)  = Vector(3, 3)
- Implement a singleton Logger class which logs the message for the application
- Create an observer pattern where multiple subscribers (observers) get notified when a NewsAgency publishes news.
- Create an iterator class EvenNumbers that generates even numbers up to a given limit.

Solutions
https://chatgpt.com/share/67c9954e-b020-8009-96c2-bf122a85b7fe


### Intermediate
- Implement a dataframe like class
- implement the Tic Tac Toe Game in OOP fashion.
- Design a Library class
- Design a Bank Account system
- Design a Simple ATM simulation
- Design a LRU(Least Recently Used) Cache

### Advanced
- E commerce
- Hotel Booking
- Chess Game

- Event Management System
- Ride Sharing system
- Social Media
- Stock Trading system
- Codecrafters Exercises: Free for 7 days

Reference
- https://chatgpt.com/share/67c997f5-4810-8009-b583-2069621025dd
- https://codecrafters.io/ -->


