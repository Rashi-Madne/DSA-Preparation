'''Problem statement

Write a Python program that accepts a string and checks whether it is a palindrome.

A palindrome reads the same forwards and backwards.

Requirements:
1. Accept a string from the user.
2. Ignore spaces.
3. Ignore uppercase/lowercase differences.
4. Do not use [::-1] or any reverse function.
5. Print whether the string is a palindrome'''

str=input("Enter the string: ")
str=str.replace(" ","").lower()

left=0
right=len(str)-1

while left<right:
    if str[left]==str[right]:
        left+=1
        right-=1
    else:
        print("Not a palindrome")
        break
else:
    print ("The string entered is a palindrone")

