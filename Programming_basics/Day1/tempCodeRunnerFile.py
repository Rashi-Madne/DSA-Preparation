Num=int(input("How many numbers are there in all : "))
num=[]

for i in range(Num):
    number=int(input("Enter the num :"))
    if number not in num:
        num.append(number)
    else:
        continue

print(num)