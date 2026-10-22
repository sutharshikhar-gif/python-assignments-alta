n=int(input("enter a no. "))
t = int(input("enter end no. "))
for i in range (n,t-1,-1):
    if i%2!=0:
        print(i)