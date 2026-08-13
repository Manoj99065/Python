# num1=int(input("Enter the value of num1 = "))
num1=int(input("Enter the value of num1 = "))
# flag =False
# if(num1==1):
#     print("Num1 is non prime num =",num1)
# elif(num1>1):
#     for i in range(2,num1):
#      if(num1%i)==0:
#         flag =True
#         break
# if(flag):
#         print("num is not prime",num1)
# else:
#         print("num is prime = ",num1)

# count=0

# for i in range(1,num1+1):
#    if num1%i==0:
#       count=count+1
# if count==2:
#    print("number is prime",num1,"div=",count)
# else:
#    print("not prime",num1,"div=",count)


count=0
for i in range(1,num1+1):
    if(num1%i==0):
        count=count+1
if(count==2):
    print("This is prime num",num1,"div=",count)
else:
    print("This is not prime num",num1,"div",count)