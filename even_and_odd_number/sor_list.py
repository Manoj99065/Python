num1=int(input("Enter the value of num1 = "))
num2=int(input("Enter the value of num2 = "))
num3=int(input("Enter the value of num3 = "))
if(num1>num2 and num2>num3):
   print("print the value is = ",num1)
   print("print the value is = ",num2)
   print("print the value is = ",num3)
elif(num2>num3 and num3>num1):
   print("print the value is = ",num2)
   print("print the value is = ",num3)
   print("print the value is = ",num1)
elif(num3>num1 and num1>num2):
   print("print the num = ",num3)
   print("print the num = ",num1)
   print("print the num = ",num2)
elif(num3>num1 and num2>num1):
   print("print the num = ",num3)
   print("print the num = ",num2)
   print("print the num = ",num1)
elif(num2>num3 and num1==num3):
   print("print the num = ",num2)
   print("print the num = ",num1)
   print("print the num = ",num3)
elif (num1<num2 and num2>num3):
   print("print the num = ",num2)
   print("print the num = ",num1)
   print("print the num = ",num3)
elif(num1>num2 and num2==num3):
   print("print the num = ",num1)
   print("print the num = ",num2)
   print("print the num = ",num3)
elif(num1==num2 and num2<num3):
   print("print the num = ",num1)
   print("print the num = ",num2)
   print("print the num = ",num3)
elif(num1>num2 and num2<num3):
   print("print the num = ",num1)
   print("print the num = ",num3)
   print("print the num = ",num2)
