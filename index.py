print("Hello world!")
# python data types
student_name = "John Doe"
age = 23
mpesa_balance = 300.76
is_present = True
print(student_name)
print(f"Good morning {student_name}, Happy Birthday! You just turned {age}. Your mpesa balance is {mpesa_balance}")
# loan terms for lending student loans
# 1. Must be above 18yrs.
# 2. Must have a savings balance of kes 1000 and above
if age>=18 and mpesa_balance>=1000.00:
    print(f"Hello {student_name} your are eligible for student loan.")
else:
    print(f"Hello {student_name} you do not qualify for student loan.")
