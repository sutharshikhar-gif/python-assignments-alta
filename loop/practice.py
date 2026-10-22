a = int(input("Enter start number "))
b = int(input("enter end "))
print("ascending no.")
for i in range(a,b+1):
    print(i)
print("even no. ")
for j in range(a,b+1):
    if j%2==0:
        print(j)
print("5 multiples ")
for k in range (1,6):
    n=k*a
    print(n)
print(" reverse")
for l in range(b,a-1,-1):
    print(l)
