'''Prime Numbers in a Range
Task: Write a Python program that:
1. Takes two integers: start and end.
2. Finds all prime numbers between them (inclusive).
3. Stores the prime numbers in a list.
4. Prints the list and the total count.'''

start=int(input("Enter the starting num : "))
end=int(input("Enter the ending num : "))
prime_nos=[]

for i in range(start,end+1):
    if i>1:
        is_prime=True

        for j in range(2,i):
            if i%j==0:
                is_prime=False
                break

        if is_prime:
            prime_nos.append(i)
print(prime_nos)