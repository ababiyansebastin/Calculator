import pytest
from calculator import add, subtract, multiply, divide
from batch_calculator import process_calculation

def test_divide_by_zero_returns_error():
    assert process_calculation("divide","8","0") == ("ERROR", "", "DIVISION_BY_ZERO")

def test_add_positive_and_negative_numbers():
    assert process_calculation("add","7","3",) == ("OK", 10.0, "")
    assert process_calculation("add","7","-3",) == ("OK", 4.0, "")

def test_subtract_with_decimals():
    status, result, error = process_calculation("subtract","6.6","2.2")
    assert status == "OK"
    assert result == pytest.approx(4.4)
    assert error == ""

def test_multiply_with_whitespace_and_zero():
    assert process_calculation(" multiply\t", " -2.5", " 5 ") == ("OK", -12.5, "")
    assert process_calculation("multiply", "0", "-99.9") == ("OK", 0.0, "")

def test_divide_valid_decimals():
    status, result, error = process_calculation("\tdivide ", "7.5", "-2.5")
    assert status == "OK"
    assert result == pytest.approx(-3.0)
    assert error == ""

def test_unknown_operation_and_case_sensitivity():
    assert process_calculation("ADD", "6", "4") == ("ERROR", "", "UNKNOWN_OPERATION")
    assert process_calculation("SUBtract", "5", "5") == ("ERROR", "", "UNKNOWN_OPERATION")
    assert process_calculation("hello", "3", "7") == ("ERROR", "", "UNKNOWN_OPERATION")
    assert process_calculation("   ", "2", "8") == ("ERROR", "", "UNKNOWN_OPERATION")

def test_invalid_number_cases():
    assert process_calculation("add", "hi", "6") == ("ERROR", "", "INVALID_NUMBER")
    assert process_calculation("multiply", "6", "  ") == ("ERROR", "", "INVALID_NUMBER")
    assert process_calculation("subtract", "hi", "6") == ("ERROR", "", "INVALID_NUMBER")
    assert process_calculation("divide", "goodbye", "6") == ("ERROR", "", "INVALID_NUMBER")

def test_error_priority_order():
    assert process_calculation("WOW", "bye", "7") == ("ERROR", "", "UNKNOWN_OPERATION")
    assert process_calculation("divide", "bye", "0") == ("ERROR", "", "INVALID_NUMBER")

def test_original_calculator_functions():
    assert add(3, 7) == 10
    assert subtract(9, 3) == 6
    assert multiply(-4, 5) == -20
    assert divide (21, 7) == pytest.approx(3.0)
