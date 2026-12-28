'''Take a list of integers and group numbers according to how many times they appear.'''

num=list(map(int,input("Enter the numbers : ").split()))
frequency={}

for i in num:
    if i in frequency:
        frequency[i]+=1
    else:
        frequency[i]=1

print(frequency)