numbers=int(input("How many numbers are there in all ? : "))
n=[]

for i in range(numbers):
    num=int(input("enter the number: "))
    n.append(num)

largest=None
second_largest=None

for num in n:
    if largest is None:
        largest=num

    elif num>largest:
        second_largest=largest
        largest=num

    elif num<largest:
        if second_largest is None or num>second_largest:
            second_largest=num

print(largest)
print(second_largest)
        