import requests
import calculator
#1

user1 = {"alex":"16", "andrew": "15", "lotta":"16", "alica":"14", "mariella": "17"}
while True:
    try:
        a = input("input a name:")
        print(user1[a])
        break
    except KeyError as e:
        print("there is no such a name in the list, try again")
#2

try:
    a = int(float(input("input a number to convert:")))
    print(a)
except ValueError as e:
    print("the symbols are incorrect, please try again")
#3

try:
    abc = input("import the file:")
    data = requests.get(abc).json()
    with open("file.txt", "w", encoding="utf-8") as file:
        file.write("/n".join(data))
except Exception as e:
    print("the file is not found")
#4
try:
    a = int(input("input a number:"))
    b = int(input("input a second number:"))
    calculator.mul(a,b)
    print(f"{calculator.mul(a,b)}")

except Exception as e:
    print("something is wrong, please try again")
