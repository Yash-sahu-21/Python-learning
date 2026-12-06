# Python Functions

## 1. What is a Function?
A function is a block of reusable code that performs a specific task. It helps reduce code repetition and makes programs easier to understand.

## 2. Advantages of Functions
- Code reusability
- Reduces code repetition
- Easy debugging
- Better code organization
- Improves readability

## 3. Types of Functions

**1. Built-in Functions:** Already available in Python.
- `print()`
- `input()`
- `len()`
- `type()`
- `sum()`

**2. User-defined Functions:** Functions created by programmers using the `def` keyword.

## 4. Function Syntax

```python
def function_name():
    # Code
```

To execute a function, call it using its name.

```python
def greet():
    print("Hello World")

greet()
```

## 5. Parameters and Arguments

- **Parameter:** Variable defined inside the function definition.
- **Argument:** Actual value passed when calling the function.

Example:

```python
def greet(name):  # Parameter
    print("Hello", name)

greet("Yash")     # Argument
```

## 6. Return Statement

The `return` statement sends a result back from a function.

```python
def add(a, b):
    return a + b

result = add(10, 20)
print(result)
```

Output: `30`

## 7. Default Parameters

Default parameters have predefined values that are used when no argument is provided.

```python
def greet(name="Student"):
    print("Hello", name)

greet()
greet("Yash")
```

## 8. Keyword Arguments

Keyword arguments allow us to pass values using parameter names.

```python
def student(name, age):
    print(name, age)

student(age=18, name="Yash")
```

## 9. Important Points
- Use `def` to define a function.
- A function executes when it is called.
- Functions can accept parameters.
- `return` sends a value back.
- A function can be called multiple times.
- If no return statement is used, Python returns `None` by default.

## 10. Practice Questions
1. Write a function to find the square of a number.
2. Write a function to check even or odd.
3. Write a function to find the largest of three numbers.
4. Write a function to calculate factorial.
5. Write a function to calculate the area of a circle.

---
**Topic Completed:** Python Functions

**Next Topic:** Python Modules and Packages
