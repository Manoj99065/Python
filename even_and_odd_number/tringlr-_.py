s=6
for i in range (0,6):
     for j in range(6,i,-1):
         print(" ",end="")
     for j in range(i*2-1):
         print("#",end="")
           # print("*",end="")
     print(" ")
for I in range(0,6):
    for k in range(I):
       print(" ",end="")
    for kk in range(s*2-1):
        print("#",end="")
    s=s-1
    print(" ")

   #  for j in range(2):
   #          print("")
   #  for j in range(i*2-1):
   #      print("*",end="")
   #  print("")
