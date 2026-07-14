#password checker

while True:
    password = input("Enter password: ")

    if len(password) < 8:
        print("Password must have 8 characters.\n")
    elif password.islower():
        print("Add a capital letter.")
    elif password.isalpha():
        print("Add a number.")
    elif password.isalnum():
        print("Add a special character.")
    else:
        print("Password is strong.")
        break