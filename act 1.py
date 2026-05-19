#Take input
print("Half pryid pattren of stars (*):")
n=int(input("enter the number of rows :"))

for i in range(n):
#inner loop to handle number of columns
    for j in range(i+1):
    #display result
        print("*",end="")
    print()