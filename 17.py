#more about indexing in list

a=[11,12,20,40,"Apon"]
print(a[-3])
print(a[-1])
print(a)
a[-3]="Shreya" #Changed in memory
print(a)
if 20 in a:
    print("the number is found")
else:
    print("the number is not found")

#traversing in a list

a=[11,12,40,"Apon"]


for i in range (-1,-len(a)-1,-1):
    print(a[i])

for i in range (len(a)-1,-1,-1):
    print(a[i])

b=[[0,1.5,30],[1,2,3],["Apon","Shreya"]]
print(b[2][0])
