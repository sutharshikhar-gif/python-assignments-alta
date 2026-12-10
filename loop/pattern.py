for num in range(1,6):
    for col in range(1,num+1):
        print(col,end = " ")

    print()

#for star pattern
for row in range(1,6):
    for col in range (1,row+1):
        print("*", end = " ")

    print()

#inverted star triangle
for row1 in range(5,0,-1):
    for col in range(row1):
        print ("*", end = " ")

    print()

#inverted number triangle
for row2 in range(5,0,-1):
    for col in range(row2):
        print (col+1, end = " ")

    print()

#continuous no. triangle
for row3 in range(1,6):
    for col in range(1,row3+1):
        print(row3,end = " ")

    print()

#inverted continuous
for row4 in range(5,0,-1):
    for col in range(row4):
        print (row4, end = " ")

    print()

#mirror
for row5 in range(1,6):
    for sp in range(5-row5):
        print(" ",end=" ")

    for col in range(row5):
        print("*", end= " ")

    print()

#right hollow triangle
for row6 in range(1,6):
    for col in range (1,row+1):
        if(col==1 or col==row6 or row6 == 5):
         print("*", end = " ")

        else:
            print(" ", end=" ")

    print()

#character
for num1 in range(1,6):
    for col in range(num1):
        letter=chr(65 + col)
        print(letter,end = " ")

    print()

#floyd triangle
count=1
for num1 in range(1,6):
    for col in range(num1):
        print(count,end = " ")
        count=count+1
    print()
#binery triangle

for num2 in range(1,6):
    for col in range(1,num2+1):
        if (num2+col)%2==0:
            print("1",end=" ")
        else:
            print("0",end=" ")
        
    print()


for num3 in range(1,6):
    for sp in range(5-num3):
        print(" ",end = " ")
    for col in range(num3):
        print(col+1,end = " ")

    print()








