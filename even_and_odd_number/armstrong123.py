n=153
num1=n
# print(n)
count=0
while(num1>0):
      num1=num1//10
      count=count+1
temp=n
sum=0
while(n>0):
      r=n%10
      mod=r**count
      sum=sum+mod
      print(sum)
      n=n//10
print(sum)
if(sum==temp):
      print("The number ",sum," armstrong" )
else:
      print("The number is",sum," not armstrong = ")