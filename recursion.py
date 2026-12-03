#sum of n numbers 
def sum(n):
    if n == 0 or n==1:
        return n
    else: 
        return n+sum(n-1)

print (sum(5))

#multiplication/factorial
def factorial(n):
    if n==1:
        return n
    else:
        return n*factorial(n-1)

print(factorial(6))

#fibonacci series (every number is the sum of the previous 2 numbers)

def fibonacci(n):
    if n ==0 or n==1:
        return n

    else:
        return fibonacci(n-1) +fibonacci (n-2)

print (fibonacci(7))

#a recursion is when you callthe same function inside a function