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

