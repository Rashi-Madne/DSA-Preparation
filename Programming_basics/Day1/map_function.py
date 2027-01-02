#1 Given [2, 4, 6, 8, 10], use map() and lambda to multiply every number by 3.

numbers=[2, 4, 6, 8, 10]
mul=list(map(lambda x:x*3,numbers))
print(mul)

#2 Given ["hello", "python", "placement", "coding"], use map() to find the length of every word.

words=["hello", "python", "placement", "coding"]
length=list(map(lambda x:len(x),words))
print(length)

#3 Given [10, 15, 20, 25, 30], use map() and lambda to add 5 to every number.

numbers=[10, 15, 20, 25, 30]
a=list(map(lambda x:x+5,numbers))
print(a)