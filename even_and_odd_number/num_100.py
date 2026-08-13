num=int(input("Enter the value of num ="))
count=0
for i in range(1,num+1):
    if num%i==0:
      count=count+1
if count==2:
 print("Number",num,"is prime"" , div = ",count)
else:
  print("Number",num,"is not prime"" , div",count)
