import pytest
from calculator import add, subtract, multiply, divide, CircleArea
from batch_calculator import process_calculation
def test_add():
	assert add(2, 3) == 5 
              #act #arrange  #assert
def test_divide():
	assert divide(6, 2) == 3

def test_subtract():
	assert subtract(5, 3) == 2

def test_multiply():
	assert multiply(4, 3) == 12

def test_divide_uneven():
	# Arrange
	a, b = 5, 2
	# Act
	result = divide(a, b)
	# Assert
	assert result == 2.5

def test_circleArea():
	assert CircleArea(-4) == "Error"

def test_processCalculation():
	assert process_calculation("add", "2", "3") == ("OK", 5, "")
	assert process_calculation("subtract", "7", "3") == ("OK", 4, "")
	assert process_calculation("multiply", "5", "4") == ("OK", 20, "")
	assert process_calculation("divide", "9", "3") == ("OK", 3, "")
	assert process_calculation("add", "-8", "1") == ("OK", -7, "")
	assert process_calculation("multiply", "3.3", "3")[1] == pytest.approx(9.9)
	assert process_calculation(" add ", " 2 ", " 3 ") == ("OK", 5, "")
	assert process_calculation("ad", "2", "3") == ("ERROR", "", "UNKNOWN_OPERATION")
	assert process_calculation("add", "two", "3") == ("ERROR", "", "INVALID_NUMBER")
	assert process_calculation("divide", "5", "0") == ("ERROR", "", "DIVISION_BY_ZERO")
	assert process_calculation("div", "two", "0") == ("ERROR", "", "UNKNOWN_OPERATION")
	assert process_calculation("divide", "two", "0") == ("ERROR", "", "INVALID_NUMBER")


