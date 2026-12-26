'''Student Marks Ranking
Task: Write a Python program that:
1. Takes the names and marks of students.
2. Finds the highest marks.
3. Displays the name and marks of every student who scored the highest.
4. Handles ties correctly.'''

Total_students=int(input("Enter the total number of students : "))
Result={}
highest_marks=None

for i in range(Total_students):
    name=input("Enter the name of student : ")
    marks=int(input("Enter marks of student : "))

    Result[name]=marks

    if highest_marks is None or highest_marks<marks:
        highest_marks=marks

print("Highest marks:", highest_marks)
print("Top Scorers : ")

for name in Result:
    if Result[name]==highest_marks:
        print(name,"-",Result[name])