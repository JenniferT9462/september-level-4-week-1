# Define variables 
first_name = "Jennifer"
last_name = 'Tarleton'
age = 43
tuition_balance = 2390.67
is_Active = True


# Use print() and f-strings to generate a
# "Student Enrollment Report" that displays 
# all information in a professional, readable format.
print(f"-----------------------------------------------")
print(f"------------Enrollment Report------------------\n")
print(f"Full Name: {first_name} {last_name}")
print(f"Age: {age}")
print(f"Tuition Balance: {tuition_balance:.2f}")
print(f"Status: {'Active' if is_Active else 'Inactive'}")


del tuition_balance

print("\nProcess Complete: Financial records cleared from active memory.")