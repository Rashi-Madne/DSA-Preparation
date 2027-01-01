'''1. Create a function with a local variable age = 22. Print it inside the function.
2. Create a global variable score = 50. Create a function that prints it.
3. Create a global variable count = 0. Create a function that increases it by 1. Call the function three times and print the result.'''

#1
def AGE():
    age=22
    return age

print(AGE())

print()

#2
score=50
def ABC():
    return score
print(ABC())

print()

#3
count=0
def abc():
    global count
    count+=1
    return count
print(abc())
print(abc())
print(abc())
