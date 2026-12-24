from math import factorial

print("This program calculates the summation of all the digits in the factorial of a given number.")
while True:
    try: 
        num = int(input("Enter a non-negative integer: "))
        if num < 0:
            print("Please enter a non-negative integer.")
            continue
        else:
            break
        
    except ValueError:
        print("Invalid input. Please enter a valid integer.")
        continue

result = factorial(num)

digit_sum= sum(int(digit) for digit in str(result))

print(f"The summation of all the digits in {num}!, that is {result},100 is: {digit_sum}")

