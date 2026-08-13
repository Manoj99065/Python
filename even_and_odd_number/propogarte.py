# num=7
# for i in range(100):
#    print(num)
#    num=num+3
#    print(num)
#    num=num-2+


print(" Oh nm shivay")
for row in range(1,6):
    for col in range(1,6):
       if(col==1 and row<=3)or (row==3 and col>=1) or (col==5 and row>=3) or (col>=3 and row==1) or (col==3 and row>=1)or (row==5 and col<=3):
            print(" * ",end="")
       else:
            print("   ",end="")
    print("")
  





## write a python program to create a tringle
# for i in range(5):
#   for j in range(i,0,-1):
#     print("#",end="")
#   for k in range(0,i,+1):
#     print("",end="")
#   print("")