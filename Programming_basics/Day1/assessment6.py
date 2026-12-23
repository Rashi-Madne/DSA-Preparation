'''Problem Statement:

Write a Python program that accepts n integers from the user and finds the second-largest distinct number among them.

Requirements:
1. Ask the user how many numbers they want to enter.
2. Accept all n integers and store them in a list.
3. Find the largest and second-largest distinct numbers.
4. Do not use sort(), sorted(), max(), or set().
5. Handle duplicate numbers correctly.
6. If no second-largest distinct number exists, display an appropriate message.'''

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

print("largest num is : ",largest)
print("second_largest num is :",second_largest)
        