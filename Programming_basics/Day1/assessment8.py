'''Problem statement

Write a Python program that accepts a string and counts how many times each character appears.

Requirements:
1. Ignore spaces.
2. Ignore uppercase/lowercase differences.
3. Use a dictionary to store character frequencies.
4. Do not use Counter() or .count()'''

str=input("Enter the string : ")
str=str.lower().replace(" ","")
frequency={}


for char in str:
    if char in frequency:
        frequency[char]+=1
    else:
        frequency[char]=1

for char in frequency:
    print(char,":",frequency[char])