#task1

print("the password should include letters and numbers")
print("thr password should include at least 8 symbols")


def check_password(password:input):

    result = []
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZÖÄÜabcdefghijklmnopqrstuvwxyzßöäü"
    numbers = "0123456789"
    spec_signs = "!§$%&/()=?´*-:;,.-<>|{[]}^°+"
    if len(password) < 8:
        return "the password should include at least 8 symbols"
    if not any(char in spec_signs for char in password):
        return "the password should include special signs"
    if not any(char in alphabet for char in password):
       return "the password should include letters"
    if not any(char in numbers for char in password):
        return "the password should include numbers"


    return "Password is valid"

a = input("password: ")

print(check_password(a))

#task2

import random
print("TOPICS:")
print("1. school")
print("2. sports")
print("3. animals")
print("4. computer")

school = ["history", "english", "math", "sport"]
sports = ["football", "handball", "basketball", "tennis"]
animals = ["dog", "lion", "sheep", "ant"]
computer = ["camera", "cpu", "screen", "keyboard"]
choice = input("choose a topic of the list:")
if choice == "school":
     word = random.choice(school)
     list = []
     for c in word:
         list.append('_')

     while True:
         letter1 = input("letter:").lower()[0]
         for i in range(len(word)):
             if letter1 == word[i]:
                 list[i] = letter1
                 print(" ".join(list))
elif choice == "sports":
    word = random.choice(sports)
    list = []
    for c in word:
        list.append('_')

    while True:
        letter1 = input("letter:").lower()[0]
        for i in range(len(word)):
            if letter1 == word[i]:
                list[i] = letter1
                print(" ".join(list))
elif choice == "animals":
    word = random.choice(animals)
    list = []
    for c in word:
        list.append('_')

    while True:
        letter1 = input("letter:").lower()[0]
        for i in range(len(word)):
            if letter1 == word[i]:
                list[i] = letter1
                print(" ".join(list))
elif choice == "computer":
    word = random.choice(computer)
    list = []
    for c in word:
        list.append('_')

    while True:
        letter1 = input("letter:").lower()[0]
        for i in range(len(word)):
            if letter1 == word[i]:
                list[i] = letter1
                print(" ".join(list))