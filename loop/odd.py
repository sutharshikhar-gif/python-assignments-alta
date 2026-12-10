s = int(input("Enter start number: "))
t = int(input("Enter end number: "))

if s % 2 == 0:
    s=s+1

for i in range(s, t+1, 2):
    print(i)