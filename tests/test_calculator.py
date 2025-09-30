from string_calculator.calculator import add

"""
Task 1: Create a simple String calculator 
Input: a string of comma-separated numbers
Output: an integer, sum of the numbers

Examples:
Input: “”, Output: 0
Input: “1”, Output: 1
Input: “1,5”, Output: 6
"""

# Task 1.1 Return 0 for an empty string
def test_add_empty_string_returns_zero():
    assert add("") == 0

# Task 1.2 Return the value for a single number
def test_add_single_number_returns_value():
    assert add("1") == 1

# Task 1.3 Return the sum for two numbers
def test_add_two_numbers_returns_sum():
    assert add("1,5") == 6

# Task 2: Allow the add method to handle any amount of numbers.
def test_add_multiple_numbers_returns_sum():
    assert add("1,2,3,4,5") == 15
    assert add("10,20,30") == 60

# Task 3: Allow the add method to handle new lines between numbers (instead of commas). ("1\n2,3" should return 6)
def test_add_numbers_with_newlines():
    assert add("1\n2,3") == 6