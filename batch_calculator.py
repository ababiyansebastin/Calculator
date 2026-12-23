"""Complete this function for the SCCM4910 coursework.

Place this file beside your existing lab calculator.py. The runner and
file handling are supplied; write your own processing logic and tests.
"""

from calculator import add, subtract, multiply, divide


def process_calculation(operation, a_text, b_text):
    """Return (status, result, error_code) for one calculation."""
    operations = {
	"add": add,
	"subtract": subtract,
	"multiply": multiply,
	"divide": divide,
    }

    if not isinstance(operation, str):
        return ("ERROR", "", "UNKNOWN_OPERATION")
    op = str(operation).strip()
    if op not in operations:
        return ("ERROR", "", "UNKNOWN_OPERATION")

    try:
        a = float(str(a_text).strip())
        b = float(str(b_text).strip())
    except ValueError:
        return ("ERROR", "", "INVALID_NUMBER")

    if a != a or b != b or abs(a) == float("inf") or abs(b) == float("inf"):
       return ("ERROR", "", "INVALID_NUMBER")
    if op == "divide" and b == 0:
       return ("ERROR", "", "DIVISION_BY_ZERO")

    result = operations[op](a,b)
    return("OK", result, "")




