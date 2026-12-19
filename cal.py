a=int(input("Enter a number: "))
b=int(input("Enter another number: "))
n=int(input("Enter the power: "))
sum=a+b
sub=a-b
div=a/b
mul=a*b
pow=(a**n, b**n)
mod=a%b
sqr=(a**0.5, b**0.5)
print(f"The sum of {a} and {b} is: {sum}")
print(f"The difference of {a} and {b} is: {sub}")
print(f"The division of {a} by {b} is: {div}")
print(f"The multiplication of {a} and {b} is: {mul}")
print(f"The power of {a} and {b} raised to {n} is: {pow}")
print(f"The modulus of {a} and {b} is: {mod}")
print(f"The square root of {a} and {b} is: {sqr}")
