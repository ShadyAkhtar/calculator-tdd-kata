from string_calculator.calculator import add
import pytest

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
    # Additional test case
    assert add("4\n5\n6") == 15

"""
# Task 4: Support different delimiters:
To change the delimiter, the beginning of the string will contain a separate line that looks like this: "//[delimiter]\n[numbers…]". 
For example, "//;\n1;2" where the delimiter is ";" should return 3.
"""
def test_add_with_custom_delimiter():
    assert add("//;\n1;2") == 3
    assert add("//|\n10|20|30") == 60

# Task 5: Calling add with a negative number will throw an exception: "negative numbers not allowed <negative_number>".
# If there are multiple negative numbers, show all of them in the exception message, separated by commas.

def test_add_raises_exception_for_negative_numbers():
    with pytest.raises(ValueError) as excinfo:
        add("-1,2,3")
    assert str(excinfo.value) == "negative numbers not allowed: -1"

    with pytest.raises(ValueError) as excinfo2:
        add("1,-2,-3,4")
    assert str(excinfo2.value) == "negative numbers not allowed: -2,-3"

# Task 6: Numbers bigger than 1000 should be ignored, so adding 2 + 1001 = 2

def test_numbers_greater_than_1000_are_ignored():
    assert add("2,1001") == 2
    assert add("1000,1") == 1001

# Task 7: Delimiters can be of any length with the following format: “//[delimiter]\n” for example: “//[***]\n1***2***3” should return 6
def test_custom_delimiter_of_any_length():
    assert add("//[***]\n1***2***3") == 6