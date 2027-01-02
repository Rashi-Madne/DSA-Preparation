'''Problem 1: Employee Information

Create employee_details(**kwargs).

Requirements:
- Accept employee details such as name, ID, department and salary.
- Print every key-value pair.
- If no details are provided, print "No employee details provided".'''

def details(**kwargs):
    if len(kwargs)==0:
        print("No details provided")
        return

    for key,value in kwargs.items():
        print(key,":",value)

details(name="Rashi",age=21,city='Nagpur')


'''Problem 2: Student Profile

Create student_profile(name, **details).

Requirements:
- name must be a normal parameter.
- Other details must be accepted using **details.
- Print the student's name.
- Print all additional information.
- If the city is missing, display "City not provided".'''

def student_profile(name,**details):
    print("Student name:",name)
    for key,value in details.items():
        print(key,":",value)
    print("City:",details.get("city","city not provided" ))

student_profile("Rashi",age=12,degree="Mtech CSE")

'''Problem 3: Flexible Calculator

Create calculator(operation, *numbers, **options).

Requirements:
- operation can be "add", "multiply" or "sum".
- *numbers accepts multiple numbers.
- **options accepts optional settings.
- If round_result=True is provided, round the final answer to two decimal places.
- Handle an empty number list.
- Handle unsupported operations.'''

def calculator(operation,*numbers,**options):
    if len(numbers)==0:
        return "No numbers provided"
    
    if operation=="add" or operation=="sum":
        result=0
        for num in numbers:
            result+=num
    elif operation=="multiply":
        result=1
        for num in numbers:
            result*=num
    else:
        return "unsupported operation"

    if options.get("round_result",False):
        result=round(result,2)

    return result
print (calculator("add",43,434,54))
print(calculator("add", 10.1234, 20.5678, round_result=True))
print(calculator("add"))
print(calculator("divide", 10, 20))