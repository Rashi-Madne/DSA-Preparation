#1 Create a lambda function that accepts a number and returns its square.
number=int(input("enter a num: "))
square=lambda number: number*number
print(square(number))

#2 Create a lambda function that accepts two numbers and returns the larger number.
number1=int(input("Enter first number :"))
number2=int(input("Enter second number : "))
largest=lambda number1, number2 : number1 if number1>number2 else number2
print("largest number is,",largest(number1,number2))

'''3 Given:
numbers = [12, 5, 8, 21, 4, 17, 10]


Use lambda with sorted() to:
- Sort the numbers in ascending order.
- Sort them in descending order.'''

numbers = [12, 5, 8, 21, 4, 17, 10]
ascending=sorted(numbers)
descending=sorted(numbers,reverse=True)
print(ascending)
print(descending)

'''students = [
    ("Amit", 75),
    ("Rashi", 90),
    ("Neha", 85),
    ("Rahul", 60)
]


Sort the students by marks in descending order using a lambda function.'''

students = [
    ("Amit", 75),
    ("Rashi", 90),
    ("Neha", 85),
    ("Rahul", 60)
]

students.sort(key=lambda student:student[1],reverse=True)
print(students)