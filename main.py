def my_login(login,password):
    if login == "":
        return False
    elif len(password) < 8:
        return False

    else: 
        return True


login = input("Enter your login: ")
password = input("Enter your password: ")

result = my_login(login,password)

if result == True:
    print("Correct!")
else:
    print("Incorrect!!")