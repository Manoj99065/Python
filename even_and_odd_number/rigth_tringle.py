num=int(input("Enter the value of num = "))
if(num!=-num):
  num=int(input("Enter the value of num = "))
# 
#      num=int(input("Enter the value of num = "))
   
for i in range (0,num,+1):
       for j in range(num,i,-1):
         print(" ",end="")
       for j in range (i):
         print("*",end="")
       for s in range(2):
         print(" ",end="")

       for k in range(i):
         print("*",end="")
       print("")
    