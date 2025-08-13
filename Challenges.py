# Simple Calculator with Division by Zero Check
a = float(input("Enter a number: "))
b = float(input("Enter another number: "))

print("-" * 20)
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("-" * 20)

if b != 0:
    print("Division:", a / b)
    print("Modulus:", a % b)
else:
    print("Cannot divide or take modulus by zero")
print("-" * 20)
Add calculator script and choose commit directly to the Main Branch 
