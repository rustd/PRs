"""
Real Bug Demonstration: Mutable Default Arguments
This file demonstrates a real Python bug with mutable default arguments
and shows the clean, correct implementation.
"""

print("=== Real Bug: Mutable Default Arguments ===")
print("This demonstrates one of the most common Python gotchas")

# BUGGY CODE: Mutable default argument
def add_item_buggy(item, item_list=[]):
    """
    BUG: Using mutable list as default argument
    This leads to unexpected behavior where the same list is shared across calls
    """
    item_list.append(item)
    return item_list

print("\n--- Buggy Behavior ---")
print("First call:", add_item_buggy("apple"))
print("Second call:", add_item_buggy("banana"))  # Unexpectedly includes "apple"!
print("Third call:", add_item_buggy("cherry"))   # Includes all previous items!

# CLEAN CODE: Proper handling of mutable defaults
def add_item_clean(item, item_list=None):
    """
    CLEAN: Use None as default and create new list if needed
    This ensures each call gets its own list
    """
    if item_list is None:
        item_list = []
    item_list.append(item)
    return item_list

print("\n--- Clean Behavior ---")
print("First call:", add_item_clean("apple"))
print("Second call:", add_item_clean("banana"))  # Only contains "banana"
print("Third call:", add_item_clean("cherry"))   # Only contains "cherry"

print("\n=== Another Real Bug: Incorrect Loop Modification ===")

# BUGGY CODE: Modifying list while iterating
def remove_negatives_buggy(numbers):
    """
    BUG: Modifying list while iterating over it
    This can skip elements or cause unexpected behavior
    """
    for num in numbers:
        if num < 0:
            numbers.remove(num)  # Dangerous: modifies list during iteration
    return numbers

print("\n--- Buggy List Modification ---")
test_list = [1, -2, 3, -4, 5, -6]
print("Original list:", test_list)
result_buggy = remove_negatives_buggy(test_list.copy())  # Use copy to avoid modifying original
print("After buggy removal:", result_buggy)
print("Notice: -4 and -6 are still there! (skipped due to index shifting)")

# CLEAN CODE: Safe list modification
def remove_negatives_clean(numbers):
    """
    CLEAN: Create new list or iterate backwards
    Method 1: List comprehension (recommended)
    """
    return [num for num in numbers if num >= 0]

def remove_negatives_clean_v2(numbers):
    """
    CLEAN: Iterate backwards to safely modify in-place
    """
    for i in range(len(numbers) - 1, -1, -1):
        if numbers[i] < 0:
            numbers.pop(i)
    return numbers

print("\n--- Clean List Modification ---")
print("Method 1 (list comprehension):", remove_negatives_clean([1, -2, 3, -4, 5, -6]))
print("Method 2 (reverse iteration):", remove_negatives_clean_v2([1, -2, 3, -4, 5, -6]))

print("\n=== Real Bug: Floating Point Precision ===")

# BUGGY CODE: Direct float comparison
def has_exact_change_buggy(amount, paid):
    """
    BUG: Direct comparison of floating point numbers
    Due to precision issues, this may fail unexpectedly
    """
    change = paid - amount
    return change == 0.10  # Exact comparison fails due to floating point precision

print("\n--- Buggy Float Comparison ---")
print("Has exact 10 cent change?", has_exact_change_buggy(1.00, 1.10))  # Should be True
print("Has exact 10 cent change?", has_exact_change_buggy(2.00, 2.10))  # Should be True
# Due to floating point precision, these may return False!

# CLEAN CODE: Use epsilon for float comparison
def has_exact_change_clean(amount, paid, target_change=0.10, epsilon=1e-9):
    """
    CLEAN: Use epsilon for floating point comparison
    This accounts for precision errors
    """
    change = paid - amount
    return abs(change - target_change) < epsilon

print("\n--- Clean Float Comparison ---")
print("Has exact 10 cent change?", has_exact_change_clean(1.00, 1.10))
print("Has exact 10 cent change?", has_exact_change_clean(2.00, 2.10))

print("\n=== Real Bug: Incorrect Exception Handling ===")

# BUGGY CODE: Overly broad exception handling
def process_data_buggy(data):
    """
    BUG: Catching all exceptions hides real issues
    """
    try:
        # Some processing that might fail
        result = int(data) * 2
        return result
    except:  # BUG: Catches ALL exceptions, including KeyboardInterrupt, SystemExit
        print("An error occurred")
        return None

print("\n--- Buggy Exception Handling ---")
print("Processing '42':", process_data_buggy("42"))
print("Processing 'not_a_number':", process_data_buggy("not_a_number"))
# This would also catch important exceptions like KeyboardInterrupt!

# CLEAN CODE: Specific exception handling
def process_data_clean(data):
    """
    CLEAN: Catch specific exceptions you expect
    Let unexpected exceptions propagate
    """
    try:
        result = int(data) * 2
        return result
    except ValueError as e:
        print(f"Invalid number: {e}")
        return None
    except TypeError as e:
        print(f"Wrong type: {e}")
        return None
    # Other exceptions (like KeyboardInterrupt) will propagate normally

print("\n--- Clean Exception Handling ---")
print("Processing '42':", process_data_clean("42"))
print("Processing 'not_a_number':", process_data_clean("not_a_number"))
print("Processing None:", process_data_clean(None))

print("\n=== Summary: Real Bugs Demonstrated ===")
print("1. Mutable default arguments - share state between function calls")
print("2. Modifying lists during iteration - skips elements due to index shifting")
print("3. Floating point precision - direct equality comparison fails")
print("4. Overly broad exception handling - masks important system signals")
print("\nAlways test edge cases and understand language behavior!")