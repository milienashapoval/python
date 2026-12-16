alphabet = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя"
message = input("message: ")
key = 32
def encrypt(message, key):
    result = ""
    for i in range (len(message)):
        result += alphabet[(alphabet.find(message[i]) + key)]
    return result

encrypt_message = encrypt(message,key)
print(encrypt_message)