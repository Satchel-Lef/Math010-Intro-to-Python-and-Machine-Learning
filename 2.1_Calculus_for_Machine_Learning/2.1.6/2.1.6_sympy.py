from sympy import * # importing

x, y, z = symbols('x y z') # reserving variables for sympy functions. Now, x, y, z are reserved for sympy functions only.

my_polynomial = x**2 + 2*x + 3 # inputting the function x^2 + 2x + 3

derivative_of_my_polynomial = diff(my_polynomial, x) # finding the derivative function of my_polynomial with the varaible x.

print(derivative_of_my_polynomial) # printing derivative

evaluating_at_2 = derivative_of_my_polynomial.subs(x,2) # evaluating the derivative at 2.

print(evaluating_at_2) # printing the solution