"""
Python Best Practices and Common Patterns Demo
This file demonstrates various Python programming concepts and best practices.
"""

# 1. List Comprehensions vs Traditional Loops
def list_comprehension_demo():
    print("=== List Comprehensions Demo ===")

    # Traditional approach
    traditional = []
    for i in range(10):
        if i % 2 == 0:
            traditional.append(i * 2)
    print(f"Traditional: {traditional}")

    # List comprehension
    comprehension = [i * 2 for i in range(10) if i % 2 == 0]
    print(f"Comprehension: {comprehension}")

    # Dictionary comprehension
    squares = {i: i**2 for i in range(5)}
    print(f"Dictionary comprehension: {squares}")

# 2. Context Managers and File Handling
def file_handling_demo():
    print("\n=== File Handling Demo ===")

    # Safe file handling with context manager
    try:
        with open('demo_file.txt', 'w') as f:
            f.write("This is a demo file.\n")
            f.write("It will be automatically closed.\n")
        print("File written successfully")

        with open('demo_file.txt', 'r') as f:
            content = f.read()
            print(f"File content: {repr(content)}")

    except IOError as e:
        print(f"File operation failed: {e}")
    finally:
        # File is already closed by context manager
        import os
        if os.path.exists('demo_file.txt'):
            os.remove('demo_file.txt')
            print("Demo file cleaned up")

# 3. Generators vs Lists
def generator_demo():
    print("\n=== Generators vs Lists Demo ===")

    # List approach (uses more memory)
    def get_squares_list(n):
        return [i**2 for i in range(n)]

    # Generator approach (memory efficient)
    def get_squares_generator(n):
        for i in range(n):
            yield i**2

    print("Using list:")
    squares_list = get_squares_list(5)
    print(f"List: {squares_list}")
    print(f"Memory usage: {squares_list.__sizeof__()} bytes")

    print("Using generator:")
    squares_gen = get_squares_generator(5)
    print(f"Generator values: {list(squares_gen)}")
    print(f"Generator object size: {squares_gen.__sizeof__()} bytes")

# 4. Exception Handling Best Practices
def exception_handling_demo():
    print("\n=== Exception Handling Demo ===")

    def divide_numbers(a, b):
        try:
            result = a / b
            return result
        except ZeroDivisionError:
            print("Error: Division by zero!")
            return None
        except TypeError as e:
            print(f"Error: Invalid types - {e}")
            return None
        finally:
            print("Division operation completed")

    print(f"10 / 2 = {divide_numbers(10, 2)}")
    print(f"10 / 0 = {divide_numbers(10, 0)}")
    print(f"10 / 'a' = {divide_numbers(10, 'a')}")

# 5. Decorators
def decorator_demo():
    print("\n=== Decorators Demo ===")

    def timing_decorator(func):
        import time
        def wrapper(*args, **kwargs):
            start_time = time.time()
            result = func(*args, **kwargs)
            end_time = time.time()
            print(f"{func.__name__} took {end_time - start_time:.4f} seconds")
            return result
        return wrapper

    @timing_decorator
    def slow_function():
        import time
        time.sleep(0.1)
        return "Done!"

    result = slow_function()
    print(f"Result: {result}")

# 6. Lambda Functions
def lambda_demo():
    print("\n=== Lambda Functions Demo ===")

    # Traditional function
    def add(x, y):
        return x + y

    # Lambda equivalent
    add_lambda = lambda x, y: x + y

    print(f"Traditional function: {add(5, 3)}")
    print(f"Lambda function: {add_lambda(5, 3)}")

    # Using lambda with sorted
    data = [('Alice', 25), ('Bob', 30), ('Charlie', 20)]
    sorted_by_age = sorted(data, key=lambda x: x[1])
    print(f"Sorted by age: {sorted_by_age}")

# 7. Type Hints (Python 3.5+)
def type_hints_demo():
    print("\n=== Type Hints Demo ===")

    from typing import List, Dict, Optional

    def process_data(data: List[Dict[str, int]]) -> Optional[str]:
        if not data:
            return None

        total = sum(item.get('value', 0) for item in data)
        return f"Total value: {total}"

    sample_data = [
        {'name': 'item1', 'value': 10},
        {'name': 'item2', 'value': 20}
    ]

    result = process_data(sample_data)
    print(result)

    empty_result = process_data([])
    print(f"Empty data result: {empty_result}")

if __name__ == "__main__":
    print("Python Best Practices and Patterns Demonstration")
    print("=" * 50)

    list_comprehension_demo()
    file_handling_demo()
    generator_demo()
    exception_handling_demo()
    decorator_demo()
    lambda_demo()
    type_hints_demo()

    print("\n" + "=" * 50)
    print("Demo completed!")