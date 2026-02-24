number = int(input("Enter an integer: "))
i = 1 

print(f"Multiplication table for {number}:")

while i <= 10:
    result = number * i
    print(f"{number} x {i} = {result}")
    i += 1 