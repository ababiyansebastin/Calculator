from batch_calculator import process_calculation

def test_divide_by_zero_returns_error():
	assert process_calculation("divide","8","0") == ("ERROR", "", "DIVISION_BY_ZERO")
