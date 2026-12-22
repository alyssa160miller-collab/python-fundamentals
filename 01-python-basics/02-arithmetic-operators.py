# Topic: Arithmetic Operators 

#Lesson Objective: Understand How to perform mathematical calculations 
#and store the results in variables.

a = 10
b=3 

#Addition 
# + adds two values together 

addition = a + b
print(addition)


# Subtraction 
# - means find the difference between the two values

subtraction= a-b 
print(subtraction)
print("Subtraction:", subtraction )

# Multiplication 
# * multiplies two values together 

multiplication = a * b  
print(multiplication)
print("Multiplication", multiplication)

#True Division 
# / divides one value by another 
#True division returns a float 
#Float uses decimal number 

division = a / b 
print("Divison:",division) 

# Floor Division 
# // divides two values and round the result down 
# to the nearest whole-number value 

floor_division = a//b 
print("Floor Division: ", floor_division)


#Modules (Mods) 
# % returns the remainder after division  
# 3 goes into 10 3 timess with a remainder of 1

mod = a % b 
print("Remainder:", mod)

# Exponential 
# ** raises a number to a power 

power = a ** b 
print("Exponentiation:", power )



# Real World Application 
# Arithmetic Operators are used in data analytics 
# to calculate revenue,profit,averages,percentages, and other business metrics.

units_sold = 50 
unit_price= 12.50 
total_cost = 300 

revenue = units_sold * unit_price
profit  = revenue - total_cost
profit_margin = (profit /revenue) * 100 
print("Revenue:", revenue)
print("Profit:", profit )
print("Profit margin:", profit_margin)
