user="Ram"
user=user.upper()
print(user)
password="12345678"
user1=input("Enter the value of user1")
user1=user1.upper()
if(user==user1):
    password1=input("Enter the value of password")
    if(password==password1):
        print("login successful")
    else:
        print("your password is wrong")
else:
    print("user is invalid")