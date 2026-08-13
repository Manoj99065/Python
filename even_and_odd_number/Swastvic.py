print(" Oh nm shivay")
for row in range(10+1):
    for col in range(10+1):
        if(col==0 and row <5) or(row==5 and col>0)or(col==10 and row>5) or (row==0 and col>4) or (col==5 and row>0) or (row==10 and col<5)or (row==5 and col>=10) or (col==10 and row>5) or(col==4 and row>0) or (col>5 and row == 1) or(col==1)and(row<5):
            print("*",end="")
        else:
            print(" ",end="")
    print("")
