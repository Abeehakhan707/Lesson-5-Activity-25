# activity01
str1 = "codingal"
for s in str1:
    print(s)


# activity02
for i in range(0, 11, 1):
    print(i)


# activity03
adj = ["red", "healthy", "tasty"]
fruits = ["apple", "banana", "cherry"]
for x in adj:
    for y in fruits:
        print(x, y)


# activity04
i = 10
while i < 20:
    print(i)
    i += 1


# activity05 
for i in range(1, 11):
    print(f"25 x {i} = {25 * i}")


# activity06 
n = int(input("Enter your number: "))
for i in range(1, n):
    for j in range(i):
        print("*", end="")
    print()   


# activity07 
total_sum = sum(range(1, 11))
print("The sum is", total_sum)


# activity08 
prime_number = int(input("Enter your number: "))
if prime_number > 1:
    for i in range(2, int(prime_number**0.5) + 1):
        if prime_number % i == 0:
            print(f"{prime_number} is not a prime number")
            break
    else:
        print(f"{prime_number} is a prime number")
else:
    print("Prime numbers must be positive integers greater than 1")
