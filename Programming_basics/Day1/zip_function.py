'''Q1. Given two lists:
subjects = ["Python", "Java", "SQL"]
marks = [90, 85, 95]


Use zip() to combine them.'''

subjects = ["Python", "Java", "SQL"]
marks = [90, 85, 95]
a=list(zip (subjects,marks))
print(a)

'''Q2. Given:
names = ["Rashi", "Aman", "Priya"]
ages = [22, 23, 21]


Use zip() and print each person's name and age on a separate line.'''

names = ["Rashi", "Aman", "Priya"]
ages = [22, 23, 21]
for name,age in zip(names,ages):
    print(name,"-",age)


'''Q3. Given:
products = ["Laptop", "Mouse", "Keyboard"]
prices = [50000, 500, 1200]


Use zip() to create a dictionary where product names are keys and prices are values.'''

products = ["Laptop", "Mouse", "Keyboard"]
prices = [50000, 500, 1200]
c=dict(zip(products,prices))
print(c)