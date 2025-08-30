# Factorial Function

def factorial(n, show = True):
	"""-> Calculates the factorial of a number. :param n: The number to be calculated. :param show: (optional) Show the calculation or not. :return: The factorial value of a number n."""
	f = 1
	for c in range(n, 0, -1):
		if show == True:
			print(c, end = '')
			if c > 1:
				print(' x ', end = '')
			else:
				print(' = ', end = '')
		f *= c
	return f

# Testing
print(factorial(10, True))
help(factorial)