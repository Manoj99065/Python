# from functools import reduce
# Ram=[1,2,3,4,5]
# def ram(a,b):
#    return a+b
# ram1=reduce(ram,Ram)
# print(ram1)  

# a=int(input("Enter the value of j = "))
# j=1
# k=1
# for i in range(a,0,-1):
#    # print(i)
#    j=
#    k=j*k
# print("The result is after factorial is = ",k)

## write a python program to create a swastwick in python
for i in range(0,7):
   for j in range(0,7):
      if(i<=2 and j==0) or(i==3 and j>=0)or(j==6 and i>=3)or(i==0 and j>=3)or (j==3 and i>=0) or (i==6 and j<=3):
      # or(j>=2 and i==4 or (i==2 and j>=4):
         print(" * ",end="")
      else:
         print("   ",end="")
   print("")