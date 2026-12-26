'''Find Common Elements in Two Lists
Task: Write a Python program that:
1. Takes two lists of integers as input.
2. Finds elements present in both lists.
3. Stores only distinct common elements.
4. Preserves the order in which they appear in the first list.'''


L1=list(map(int,input("Enter the numbers : ").split()))
L2=list(map(int,input("Enter the numbers : ").split()))

common=[]

for i in L1:
    if i in L2:
        if i not in common:
            common.append(i)

print(common)