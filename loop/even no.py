s = int(input ("Enter start number: "))
t = int(input ("Enter end number: "))
if s % 2 == 0:
    for i in range(s, t , 2):
        print(i)
else:
    for i in range(s + 1, t , 2):
        print(i)