while True:
    password = input("Enter a password: ")

    if len(password) >= 8:

        if any(char.isdigit() for char in password):

            if any(not char.isalnum() for char in password):
                print("Strong Password")
                break
            else:
                print("Medium Password (Add at least one special character)")
        else:
            print("Medium Password (Add at least one digit)")

    else:
        print("Weak Password (Minimum 8 characters required)")
