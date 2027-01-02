#1 Given [10, 15, 20, 25, 30, 35], use filter() and lambda to extract all numbers divisible by 10.

numbers=[10, 15, 20, 25, 30, 35]
divisible=list(filter(lambda x:x%10==0,numbers))
print(divisible)

#2 Given [3, 8, 12, 17, 21, 26, 30], extract all numbers greater than 15.

nums=[3, 8, 12, 17, 21, 26, 30]
larger_than_15=list(filter(lambda x:x>15,nums))
print(larger_than_15)

#3 Given ["apple", "kiwi", "banana", "fig", "mango"], extract words having more than 4 characters.

fruits=["apple", "kiwi", "banana", "fig", "mango"]
chars=list(filter(lambda x:len(x)>4,fruits))
print(chars)