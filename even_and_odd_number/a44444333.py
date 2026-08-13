for i in range(0,7):
   for j in range(0,7):
      if(i>=0 and j==0) or (i==0 and j>=1) or (j==6 and i>=1) or (i==6 and j>=1):
       print(" 4 ",end="")
      elif(i>=1 and j==1) or (i==1 and j>=1 ) or (j== 5 and i>=2) or (i==5 and j>=2):
           print(" 3 ",end="")
      elif(i>=2 and j==2)or(i==2 and j>=2)or(j==4 and i>=2) or (i==4 and j==3):
         print(" 2 ",end="")
      else:
        print(" 1 ",end="")
   print()