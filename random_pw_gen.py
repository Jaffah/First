while True:
    import time
    import secrets
    import string
    string.ascii_letters
    string.digits
    all_chars = string.ascii_letters + string.digits
    length = int(input("Choose your password length:"))
    secrets.choice(all_chars)
    password_list = []
    for i in range(length):
        random_char = secrets.choice(all_chars)
        password_list.append(random_char)

    password = "".join(password_list)
    print("Your password is:", password)

    opp = input("Do you want to generate another password?(Y/N)").lower()
    if opp == "N" or opp == "n":
        print("Thank you for using the password generator. Goodbye!")
        time.sleep(2)
        break
    elif opp == "Y" or opp == "y":
        continue