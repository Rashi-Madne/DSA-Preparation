'''Create student_result(name, marks1, marks2, marks3).

The function should return:
- Total marks
- Average marks
- Highest marks'''

def student_result(name,marks1,marks2,marks3):
    total=marks1+marks2+marks3
    average=total/3
    highest=max(marks1,marks2,marks3)

    return total,average,highest

name = input("Enter your name: ")
m1 = int(input("Enter first subject marks: "))
m2 = int(input("Enter second subject marks: "))
m3 = int(input("Enter third subject marks: "))

total,average,highest=student_result(name,m1,m2,m3)

print("Name: ",name)
print("Total:", total)
print("Average:", average)
print("Highest marks:", highest)


