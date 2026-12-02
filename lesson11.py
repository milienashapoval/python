print("the password should include letters and numbers")
print("thr password should include at least 8 symbols")



def check_password(password:input):

    result = []
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    numbers = "0123456789"
    if len(password) < 8:
        return False
    elif password[0] in alphabet:
        return print("the password should include numbers")
    elif password[0] in numbers:
       return print("the password should include letters")
    else:
        return result

a = input("password: ")

print(check_password(a))
