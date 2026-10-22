a = int(input("Enter start number: "))
b = int(input("Enter end number: "))
c = int(input("Enter divisor: "))

for i in range (a,b+1):
    if i%c==0:
        print(i)