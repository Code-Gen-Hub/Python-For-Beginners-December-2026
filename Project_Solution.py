# ============================================================
# Mini Project: BMI Calculators - Suggested Answers
# ============================================================
# There are different ways to solve the same problem.
# Try completing the project yourself before reading the answers.
# You can change height and weight to test each solution.

# ============================================================
# Solution 1: Basic Version (if, elif, else)
# ============================================================
# Step 1: Define two variables named height and weight
height = 1.6
weight = 45.5

# Step 2: Apply variables to the bmi calculation: weight / (height * height)
bmi_result = weight / (height * height)
print(bmi_result)

# Step 3: Based on different value
# if bmi result less than 18.5, then he is underweight
# if bmi result less than 24.9, then he is normal weight
# if bmi result less than 29.9, then he is overweight
# else he is obese

if bmi_result < 18.5:
    print("Underweight")
elif bmi_result < 25:
    print("Normal Weight")
elif bmi_result < 30:
    print("Overweight")
else:
    print("Obese")

# ============================================================
# Solution 2: Using Exponentiation Operator (**)
# ============================================================
# Step 1: Define two variables named height and weight
height = 1.6
weight = 45.5

# Step 2: Apply variables to the bmi calculation: weight / (height * height)
# height ** 2 gives the same mathematical result as height * height.
bmi_result = weight / (height ** 2)
print(bmi_result)

# Step 3: Based on different value
# if bmi result less than 18.5, then he is underweight
# if bmi result less than 24.9, then he is normal weight
# if bmi result less than 29.9, then he is overweight
# else he is obese

if bmi_result < 18.5:
    print("Underweight")
elif bmi_result < 25:
    print("Normal Weight")
elif bmi_result < 30:
    print("Overweight")
else:
    print("Obese")

# ============================================================
# Solution 3: Using Comparison Operators in Reverse Order
# ============================================================
# Step 1: Define two variables named height and weight
height = 1.6
weight = 45.5

# Step 2: Apply variables to the bmi calculation: weight / (height * height)
bmi_result = weight / (height * height)
print(bmi_result)

# Step 3: Based on different value
# if bmi result less than 18.5, then he is underweight
# if bmi result less than 24.9, then he is normal weight
# if bmi result less than 29.9, then he is overweight
# else he is obese

# This time, check the highest BMI category first.
if bmi_result >= 30:
    print("Obese")
elif bmi_result >= 25:
      print("Overweight")
elif bmi_result >= 18.5:
    print("Normal Weight")
else:
    print("Underweight")

# ============================================================
# Solution 4: Using input() and Type Casting
# ============================================================
# Step 1: Define two variables named height and weight
# Instead of assigning fixed values, ask the user to enter them.
# input() returns a string, so use float() to convert it to a number.
# Please enter valid numbers greater than 0.
height = float(input("Enter your height (m): "))
weight = float(input("Enter your weight (kg): "))

# Step 2: Apply variables to the bmi calculation: weight / (height * height)
bmi_result = weight / (height * height)
print(bmi_result)

# Step 3: Based on different value
# if bmi result less than 18.5, then he is underweight
# if bmi result less than 24.9, then he is normal weight
# if bmi result less than 29.9, then he is overweight
# else he is obese

if bmi_result < 18.5:
    print("Underweight")
elif bmi_result < 25:
    print("Normal Weight")
elif bmi_result < 30:
    print("Overweight")
else:
    print("Obese")
