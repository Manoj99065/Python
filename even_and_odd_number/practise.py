# num=3
# for i in range(101):
#    print(num)
#    if(i%2==0):
#       num=num+1
#    else:
#       num=num+3


# num=3
# for i in range(101):
#    if(num<=100):
#      print(num)
#      num=num+1
#      print(num)
#      num=num+3




Name="Manoj"
Name=Name.upper()
Password=12345678
name=(input("Enter the name of id = "))
name=name.upper()
if(Name==name):
   print("The user name is right ")
   password=int(input("Enter the value of password "))

   if(password==Password):
      print("the password is match open user id")
   else:
      print("wrong password")
      
else:
   print("user invlid")