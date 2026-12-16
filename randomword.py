import requests
import random

json = requests.get('https://random-word-api.herokuapp.com/all').json()
with open("words.txt", "w", encoding="utf-8")as file:
    words = file.write("\n".join(json))
    word = random.choice(json)
    print(word)
while True:
    ans = input("continue?:")
    if ans == "yes":
        word = random.choice(json)
        print(word)
    elif ans == "no":
        exit
    else:
        print("please enter yes or no")