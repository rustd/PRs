"""
Code Duplication Demonstration
This file shows examples of duplicated code and how to refactor it.
"""

# Example 1: Duplicated validation logic
print("=== Example 1: Duplicated Validation Logic ===")

# BAD: Duplicated code
def process_user_bad(user_data):
    # Validation logic duplicated
    if 'name' not in user_data:
        raise ValueError("Name is required")
    if 'email' not in user_data:
        raise ValueError("Email is required")
    if not isinstance(user_data['age'], int) or user_data['age'] < 0:
        raise ValueError("Age must be a positive integer")

    print(f"Processing user: {user_data['name']}")

def process_order_bad(order_data):
    # Same validation logic duplicated
    if 'name' not in order_data:
        raise ValueError("Name is required")
    if 'email' not in order_data:
        raise ValueError("Email is required")
    if not isinstance(order_data['age'], int) or order_data['age'] < 0:
        raise ValueError("Age must be a positive integer")

    print(f"Processing order for: {order_data['name']}")

# GOOD: Refactored with shared validation function
def validate_user_data(data):
    """Centralized validation logic"""
    if 'name' not in data:
        raise ValueError("Name is required")
    if 'email' not in data:
        raise ValueError("Email is required")
    if not isinstance(data['age'], int) or data['age'] < 0:
        raise ValueError("Age must be a positive integer")

def process_user_good(user_data):
    validate_user_data(user_data)
    print(f"Processing user: {user_data['name']}")

def process_order_good(order_data):
    validate_user_data(order_data)  # Reuse validation
    print(f"Processing order for: {order_data['name']}")

# Test the functions
test_data = {'name': 'Alice', 'email': 'alice@example.com', 'age': 30}
try:
    process_user_good(test_data)
    process_order_good(test_data)
except ValueError as e:
    print(f"Validation error: {e}")

print("\n=== Example 2: Duplicated calculation logic ===")

# BAD: Duplicated calculation
class RectangleBad:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def diagonal(self):
        import math
        return math.sqrt(self.width**2 + self.height**2)

    def is_square(self):
        return self.width == self.height

class CircleBad:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        import math
        return math.pi * self.radius**2

    def perimeter(self):
        import math
        return 2 * math.pi * self.radius

    def diagonal(self):  # This doesn't make sense for a circle!
        return 2 * self.radius

    def is_square(self):  # This doesn't make sense for a circle!
        return False

# GOOD: Abstract common interface
from abc import ABC, abstractmethod
import math

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius**2

    def perimeter(self):
        return 2 * math.pi * self.radius

print("\n=== Example 3: Duplicated string processing ===")

# BAD: Duplicated string cleaning logic
def clean_name_bad(name):
    # Duplicated cleaning steps
    if name:
        name = name.strip()
        name = name.title()
        name = ' '.join(name.split())  # Remove extra spaces
    return name or "Unknown"

def clean_address_bad(address):
    # Same cleaning logic duplicated
    if address:
        address = address.strip()
        address = address.title()
        address = ' '.join(address.split())  # Remove extra spaces
    return address or "Unknown"

# GOOD: Shared cleaning function
def clean_string(text):
    """Reusable string cleaning function"""
    if text:
        text = text.strip()
        text = text.title()
        text = ' '.join(text.split())
    return text or "Unknown"

def clean_name_good(name):
    return clean_string(name)

def clean_address_good(address):
    return clean_string(address)

# Test string cleaning
print(f"Clean name: '{clean_name_good('  john DOE  ')}'")
print(f"Clean address: '{clean_address_good('  123 main st  ')}'")

print("\n=== Example 4: Duplicated error handling ===")

# BAD: Duplicated error handling
def read_file_bad(filename):
    try:
        with open(filename, 'r') as f:
            return f.read()
    except FileNotFoundError:
        print(f"Error: File {filename} not found")
        return None
    except PermissionError:
        print(f"Error: Permission denied for {filename}")
        return None
    except Exception as e:
        print(f"Error: Unexpected error reading {filename}: {e}")
        return None

def write_file_bad(filename, content):
    try:
        with open(filename, 'w') as f:
            f.write(content)
        return True
    except FileNotFoundError:
        print(f"Error: File {filename} not found")
        return False
    except PermissionError:
        print(f"Error: Permission denied for {filename}")
        return False
    except Exception as e:
        print(f"Error: Unexpected error writing {filename}: {e}")
        return False

# GOOD: Shared error handling with decorator
def handle_file_errors(operation):
    def decorator(func):
        def wrapper(*args, **kwargs):
            try:
                return func(*args, **kwargs)
            except FileNotFoundError:
                print(f"Error: File {args[0]} not found")
                return None if operation == 'read' else False
            except PermissionError:
                print(f"Error: Permission denied for {args[0]}")
                return None if operation == 'read' else False
            except Exception as e:
                print(f"Error: Unexpected {operation} error for {args[0]}: {e}")
                return None if operation == 'read' else False
        return wrapper
    return decorator

@handle_file_errors('read')
def read_file_good(filename):
    with open(filename, 'r') as f:
        return f.read()

@handle_file_errors('write')
def write_file_good(filename, content):
    with open(filename, 'w') as f:
        f.write(content)
    return True

print("\nCode duplication demonstration completed!")
print("Key takeaways:")
print("1. Extract common logic into reusable functions")
print("2. Use inheritance and polymorphism to avoid duplicated methods")
print("3. Create utility functions for repeated operations")
print("4. Use decorators for cross-cutting concerns like error handling")