from main import my_login

def password_8():
    assert my_login("Alex","12345678") == True

def password_less_8():
    assert my_login("Alex", "12345") == False

def password_more_8():
    assert my_login("Alex", "123456789") == False

def empty_login():
    assert my_login("","12345678") == False

def empty_password():
    assert my_login("Alex","") == False