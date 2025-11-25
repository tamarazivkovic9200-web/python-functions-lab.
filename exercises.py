# Exercise 1

def calculate_area_triangle(base, height):
    return (base * height) / 2

print('Exercise 1:', calculate_area_triangle(10, 5))

# Exercise 2

def simplw_interest (principal, rate, time):
    return (principal * rate * time) / 100

print("Exercise 2:" , simplw_interest(1000, 5, 2 ))

# Exercise 3

def apply_discount (price, discount):
    return price - (price * discount / 100)
print ("Exercise 3:", apply_discount(100,25))

# Exercise 4:

def convert_temperature(temp, unit):
    unit = unit.upper()  

    if unit == 'C':
        return (temp * 9/5) + 32  # 
    elif unit == 'F':
        return (temp - 32) * 5/9  # 
    else:
        return "Invalid unit!"

print('Exercise 4:', convert_temperature(0, 'C'))

# Exercise 5:

def sum_to(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total

print('Exercise 5:', sum_to(6))

# Execise 6

def largest(a, b, c):
    return max(a, b, c)

print('Exercise 6:', largest(1, 2, 3))

# Exercise 7

def calculate_tip(bill, percentage):
    return bill * (percentage / 100)

print('Exercise 7:', calculate_tip(50, 20))

# Exercise 8: 

def product(*args):
    result = 1
    for num in args:
        result *= num
    return result

print('Exercise 8:', product(2, 5, 5))

# Exercise 9: 

def basic_calculator(a, b, operation):
    operation = operation.lower()

    if operation == 'add':
        return a + b
    elif operation == 'subtract':
        return a - b
    elif operation == 'multiply':
        return a * b
    elif operation == 'divide':
        return a / b if b != 0 else "Error: Cannot divide by zero"
    else:
        return "Invalid operation"

print('Exercise 9:', basic_calculator(10, 5, 'subtract'))
