numbers_list = [3, 5, 15, 7, 9, 10, 30, 22]

print("Fizz Buzz Game Results:")

for num in numbers_list:
    if num % 3 == 0 and num % 5 == 0:
        print(f"{num}: FizzBuzz")
    elif num % 3 == 0:
        print(f"{num}: Fizz")
    elif num % 5 == 0:
        print(f"{num}: Buzz")
    else:
        print(num)