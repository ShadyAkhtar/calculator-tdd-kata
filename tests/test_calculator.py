from string_calculator.calculator import add

def test_add_empty_string_returns_zero():
    assert add("") == 0

def test_add_single_number_returns_value():
    assert add("1") == 1

def test_add_two_numbers_returns_sum():
    assert add("1,5") == 6