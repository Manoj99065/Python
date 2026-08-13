num1=int(input("Enter the value of num1 = "))
if(num1==2 or num1==3 or num1==5 or num1==7):
    print("This is prime number",num1)
else:
  if(num1%2==0 or num1%3==0 or num1%5==0 or num1%7==0 or num1%11==0):
     print("This is prime not number ",num1)
  else:
     print("This is prime number ",num1)