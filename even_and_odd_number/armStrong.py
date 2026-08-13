# n1=int(input("Enter the value of num = "))
n=28
n1=n
count=0
while(n>0):
     n=n//10
     count=count+1
print(count)
temp=n1
print(n1)
print(temp)
while(n1>1):
     sum=0
     while(n1>0):
        r=n1%10
        mod=r**count
        sum=sum+mod
        print(sum)
        n1=n1//10
     n1=sum
print(n1)
if(sum==1):
      print("This number is happy number = ",sum)
else:
      print("This number is not unhappy number = ",sum)
