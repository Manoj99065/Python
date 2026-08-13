num=28
num1=num
count=0
while(num>0):
   num=num//10
   count=count+1
print(count)
temp=num1
print("temp = ",temp)
print(num1)
while(num1>1):
   sum=0
   while(num1>0):
      r=num1%10
      mod=r**count
      sum=sum+mod
      num1=num1//10
      print(sum)
   num1=sum
if(sum==1):
   print("This is an happy number = ",sum)
else:
   print("THis is unhappy number = ",sum)