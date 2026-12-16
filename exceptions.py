def check(age):
    if age < 0:
        raise ValueError("age cannot be negative")

try:
    age = int(input("age: "))
    check(age)
    a = int(input("input a number: "))
    b = int(input("input another number: "))
    print(a/b)

except ValueError as ve:
    print(f"Wrong value: {ve}")
except ZeroDivisionError as zde:
    print(f"diving by zero is not allowed")

print("next step")
