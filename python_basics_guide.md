# Python Basics - Easy Learning Guide

Welcome to Python! This guide will teach you Python step-by-step with simple examples.

---

## 1. Getting Started

### What is Python?
Python is a beginner-friendly programming language that's easy to read and write. It's used for web development, data analysis, automation, AI, and more!

### Your First Python Program

```python
print("Hello, World!")
```

**What it does:** Displays text on the screen.

---

## 2. Variables - Storing Information

Think of variables as labeled boxes that store information.

```python
# Storing different types of data
name = "Javeed"           # Text (string)
age = 25                  # Number (integer)
height = 5.9              # Decimal number (float)
is_student = True         # True/False (boolean)

# Using variables
print("My name is", name)
print("I am", age, "years old")
```

**Key Points:**
- No need to declare variable types - Python figures it out!
- Use `=` to assign values
- Variable names should be descriptive

---

## 3. Data Types

### Strings (Text)
```python
greeting = "Hello"
message = 'Python is fun!'  # Single or double quotes work

# String operations
full_name = "Javeed" + " " + "Ishaq"  # Joining strings
print(full_name)

# String methods
text = "python"
print(text.upper())      # PYTHON
print(text.capitalize()) # Python
print(len(text))         # 6 (length)
```

### Numbers
```python
# Integers (whole numbers)
x = 10
y = 5

# Basic math
print(x + y)   # 15 (addition)
print(x - y)   # 5  (subtraction)
print(x * y)   # 50 (multiplication)
print(x / y)   # 2.0 (division)
print(x ** 2)  # 100 (power)
print(x % 3)   # 1 (remainder)
```

---

## 4. Lists - Storing Multiple Items

Lists are like containers that hold multiple items in order.

```python
# Creating a list
fruits = ["apple", "banana", "orange", "mango"]

# Accessing items (counting starts at 0!)
print(fruits[0])   # apple
print(fruits[1])   # banana
print(fruits[-1])  # mango (last item)

# Adding items
fruits.append("grape")        # Add to end
fruits.insert(0, "strawberry") # Add at position

# Removing items
fruits.remove("banana")       # Remove by value
last_fruit = fruits.pop()     # Remove and return last item

# List length
print(len(fruits))

# Checking if item exists
if "apple" in fruits:
    print("We have apples!")
```

---

## 5. Dictionaries - Storing Key-Value Pairs

Dictionaries store information with labels (like a real dictionary with words and definitions).

```python
# Creating a dictionary
person = {
    "name": "Javeed",
    "age": 25,
    "city": "Karachi",
    "is_student": True
}

# Accessing values
print(person["name"])      # Javeed
print(person.get("age"))   # 25

# Adding/updating values
person["email"] = "javeed@example.com"
person["age"] = 26

# Removing items
del person["is_student"]

# Looping through dictionary
for key, value in person.items():
    print(f"{key}: {value}")
```

---

## 6. Conditional Statements - Making Decisions

```python
age = 18

# if statement
if age >= 18:
    print("You are an adult")

# if-else
if age >= 18:
    print("You can vote")
else:
    print("You cannot vote yet")

# if-elif-else (multiple conditions)
score = 85

if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
else:
    print("Grade: F")

# Comparison operators
# ==  equal to
# !=  not equal to
# >   greater than
# <   less than
# >=  greater than or equal to
# <=  less than or equal to
```

---

## 7. Loops - Repeating Actions

### For Loop (when you know how many times)
```python
# Loop through a list
fruits = ["apple", "banana", "orange"]
for fruit in fruits:
    print(f"I like {fruit}")

# Loop through numbers
for i in range(5):  # 0, 1, 2, 3, 4
    print(i)

# Loop with start and end
for i in range(1, 6):  # 1, 2, 3, 4, 5
    print(i)

# Loop with step
for i in range(0, 10, 2):  # 0, 2, 4, 6, 8
    print(i)
```

### While Loop (when you don't know how many times)
```python
# Count to 5
count = 1
while count <= 5:
    print(count)
    count += 1  # Same as count = count + 1

# Loop until condition is met
password = ""
while password != "python123":
    password = input("Enter password: ")
print("Access granted!")
```

---

## 8. Functions - Reusable Code Blocks

Functions are like recipes - you define them once and use them many times.

```python
# Simple function
def greet():
    print("Hello!")

greet()  # Call the function

# Function with parameters
def greet_person(name):
    print(f"Hello, {name}!")

greet_person("Javeed")

# Function with return value
def add_numbers(a, b):
    result = a + b
    return result

sum = add_numbers(5, 3)
print(sum)  # 8

# Function with default parameters
def introduce(name, age=25):
    print(f"My name is {name} and I am {age} years old")

introduce("Javeed")          # Uses default age
introduce("Ali", 30)         # Uses provided age
```

---

## 9. Input from User

```python
# Getting user input
name = input("What is your name? ")
print(f"Nice to meet you, {name}!")

# Converting input to number
age = int(input("How old are you? "))
print(f"Next year you will be {age + 1}")

# Simple calculator
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
result = num1 + num2
print(f"Sum: {result}")
```

---

## 10. Working with Files

```python
# Writing to a file
with open("notes.txt", "w") as file:
    file.write("This is my first note\n")
    file.write("Python is awesome!\n")

# Reading from a file
with open("notes.txt", "r") as file:
    content = file.read()
    print(content)

# Reading line by line
with open("notes.txt", "r") as file:
    for line in file:
        print(line.strip())  # strip() removes extra whitespace

# Appending to a file
with open("notes.txt", "a") as file:
    file.write("Adding a new line\n")
```

---

## 11. Error Handling

```python
# Try-except block
try:
    number = int(input("Enter a number: "))
    result = 100 / number
    print(f"Result: {result}")
except ValueError:
    print("That's not a valid number!")
except ZeroDivisionError:
    print("Cannot divide by zero!")
except Exception as e:
    print(f"An error occurred: {e}")
finally:
    print("This always runs")
```

---

## 12. List Comprehensions - Shortcut for Creating Lists

```python
# Traditional way
squares = []
for i in range(1, 6):
    squares.append(i ** 2)

# List comprehension (shorter!)
squares = [i ** 2 for i in range(1, 6)]
print(squares)  # [1, 4, 9, 16, 25]

# With condition
even_numbers = [i for i in range(1, 11) if i % 2 == 0]
print(even_numbers)  # [2, 4, 6, 8, 10]
```

---

## 13. Common String Operations

```python
text = "  Python Programming  "

# Useful string methods
print(text.strip())           # Remove whitespace
print(text.lower())           # Lowercase
print(text.upper())           # Uppercase
print(text.replace("Python", "Java"))  # Replace text
print(text.split())           # Split into list
print("Hello" in text)        # Check if substring exists

# String formatting
name = "Javeed"
age = 25
print(f"My name is {name} and I am {age}")  # f-string (modern)
print("My name is {} and I am {}".format(name, age))  # format method
```

---

## 14. Useful Built-in Functions

```python
# Math functions
numbers = [1, 5, 3, 9, 2]
print(max(numbers))    # 9
print(min(numbers))    # 1
print(sum(numbers))    # 20
print(len(numbers))    # 5

# Type conversion
x = "123"
print(int(x))      # Convert to integer
print(float(x))    # Convert to float
print(str(456))    # Convert to string

# Other useful functions
print(abs(-10))         # Absolute value: 10
print(round(3.7))       # Round: 4
print(sorted([3,1,2]))  # Sort: [1, 2, 3]
```

---

## Practice Exercises

### Exercise 1: Simple Calculator
```python
def calculator():
    num1 = float(input("Enter first number: "))
    operator = input("Enter operator (+, -, *, /): ")
    num2 = float(input("Enter second number: "))
    
    if operator == "+":
        print(f"Result: {num1 + num2}")
    elif operator == "-":
        print(f"Result: {num1 - num2}")
    elif operator == "*":
        print(f"Result: {num1 * num2}")
    elif operator == "/":
        if num2 != 0:
            print(f"Result: {num1 / num2}")
        else:
            print("Cannot divide by zero!")
    else:
        print("Invalid operator!")

calculator()
```

### Exercise 2: To-Do List
```python
todo_list = []

def show_menu():
    print("\n--- To-Do List ---")
    print("1. Add task")
    print("2. View tasks")
    print("3. Remove task")
    print("4. Exit")

while True:
    show_menu()
    choice = input("Choose an option: ")
    
    if choice == "1":
        task = input("Enter task: ")
        todo_list.append(task)
        print("Task added!")
    elif choice == "2":
        print("\nYour tasks:")
        for i, task in enumerate(todo_list, 1):
            print(f"{i}. {task}")
    elif choice == "3":
        task_num = int(input("Enter task number to remove: "))
        if 0 < task_num <= len(todo_list):
            removed = todo_list.pop(task_num - 1)
            print(f"Removed: {removed}")
        else:
            print("Invalid task number!")
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice!")
```

### Exercise 3: Number Guessing Game
```python
import random

def guessing_game():
    number = random.randint(1, 100)
    attempts = 0
    
    print("I'm thinking of a number between 1 and 100")
    
    while True:
        guess = int(input("Your guess: "))
        attempts += 1
        
        if guess < number:
            print("Too low!")
        elif guess > number:
            print("Too high!")
        else:
            print(f"Correct! You got it in {attempts} attempts!")
            break

guessing_game()
```

---

## Next Steps

1. **Practice Daily**: Write small programs every day
2. **Build Projects**: Create simple projects like:
   - Password generator
   - Quiz game
   - Expense tracker
   - Weather app (using APIs)
3. **Learn Libraries**: Explore popular Python libraries:
   - `requests` - for web requests
   - `pandas` - for data analysis
   - `flask` - for web development
   - `pygame` - for game development

---

## Quick Reference

### Common Mistakes to Avoid
- Forgetting the colon `:` after if/for/while/def
- Wrong indentation (Python uses spaces/tabs for code blocks)
- Using `=` instead of `==` for comparison
- Forgetting to convert input() to int/float
- Index out of range (accessing list[5] when list has only 3 items)

### Best Practices
- Use meaningful variable names (`age` not `a`)
- Add comments to explain complex code
- Keep functions small and focused
- Test your code frequently
- Use f-strings for string formatting

---

**Happy Coding! 🐍**
