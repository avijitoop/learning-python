#Pattern 1
a=int(input("Enter the number of rows: "))
for row in range(a):
    for col in range(row):
        print("*",end="   ")
    print("")
    
#Pattern 2
for row in range (10):
    for col in range(row+1):
        print(chr(97+row),end=(" "))
    print("")