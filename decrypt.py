with open ("lesson10.py") as file:
    encrypted_text = file.read()
key = int(input("Enter the key for decryption: "))
def decrypt(text,key):
    result = ""
    for i in text:
      index = text.index(i) - 1
      print(f"{i} - {index}")
      result += text[index]
    return result
decrypted_text = decrypt(encrypted_text,key)
print(decrypted_text)
