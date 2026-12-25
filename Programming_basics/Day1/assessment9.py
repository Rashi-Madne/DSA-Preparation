'''Problem: Remove duplicates while preserving order
Task: Write a Python program that removes duplicate elements from a list while keeping the original order.

Rules:
1. Do not use set().
2. Do not use dict.fromkeys().
3. Preserve the original order.
4. Build the result yourself using a loop.'''

Num=int(input("How many numbers are there in all : "))
num=[]

for i in range(Num):
    number=int(input("Enter the num :"))
    if number not in num:
        num.append(number)

print(num)

#for loops automatically move to the next item after executing the current iteration.