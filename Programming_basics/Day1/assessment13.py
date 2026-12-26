'''Digit Analysis of an Integer
Write a Python program that takes an integer and calculates:
1. Sum of its digits.
2. Number of digits.
3. Reverse of the number.'''

num=int(input("Enter an integer : "))

remove_negative=abs(num)

sum_of_digits=0
count=0
reverse=0

while remove_negative>0:
    digit=remove_negative%10

    sum_of_digits=sum_of_digits+digit
    count=count+1
    reverse=reverse*10+digit

    remove_negative=remove_negative//10

print(sum_of_digits)
print(count)
print(reverse)