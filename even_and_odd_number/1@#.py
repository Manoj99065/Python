num=int(input("Enter the value of num = "))
for i in range(0,num):
    for j in range(num,i,-1):
        print(" ",end="")
   #  print(" ")
    for j in range(0,i*2-1):
        print("*",end="")
    print(" ")