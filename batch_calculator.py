from calculator import add, subtract, multiply, divide


def process_calculation(operation, a_text, b_text):
	operation = operation.strip()
	a_text = a_text.strip()
	b_text = b_text.strip()
	if operation not in ["add", "subtract", "multiply", "divide"]:
		return("ERROR", "", "UNKNOWN_OPERATION")
	try:
		a_text = float(a_text)
		b_text = float(b_text)
	except ValueError:
		return("ERROR", "", "INVALID_NUMBER")

	if operation == "divide" and b_text == 0.0:
		return("ERROR", "", "DIVISION_BY_ZERO")
	if operation == "add":
		result = add(a_text, b_text)
	elif operation == "subtract":
		result = subtract(a_text, b_text)
	elif operation == "multiply":
		result = multiply(a_text, b_text)
	elif operation == "divide":
		result = divide(a_text, b_text)
	return("OK", result, "")
