#1
def add(*args):
    total=0

    for num in args:
        total+=num
    return total

print(add(54,65))
print(add(54,34,34,4444445,65))

#2
def average(*marks):
    total=0
    if len(marks)==0:
        return("no marks provided")
    for mark in marks:
        total+=mark
    avg=total/len(marks)
    return avg
print(average())
print(average(34,45,45,45,54,34,5))

#3
def largest_no(*numbers):
    if len(numbers)==0:
        return "no numbers provided"
    
    largest=numbers[0]
    for num in numbers:
        if num>largest:
            largest=num
    return largest

print(largest_no(54,65,67,24,56))