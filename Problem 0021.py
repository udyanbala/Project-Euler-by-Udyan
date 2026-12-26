def inputTaker(prompt: str) -> int:
    """Take input from the user and validate it as a positive integer."""
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                raise ValueError("Please enter a positive integer.")
            return value
        except ValueError as e:
            print(e)


def sum_of_divisors(n: int) -> int:
    """Calculate the sum of proper divisors of n."""
    if n <= 1:
        return 0

    divisors_sum = 1
    limit = int(n**0.5) + 1
    for i in range(2, limit):
        if n % i == 0:
            divisors_sum += i
            paired = n // i
            if paired != i:
                divisors_sum += paired

    return divisors_sum


def amicable_pair(num: int) -> set[int] | None:
    """Return {num, partner} if num is part of an amicable pair, else None."""
    partner = sum_of_divisors(num)
    if partner != num and partner > 1 and sum_of_divisors(partner) == num:
        return {num, partner}
    return None


def main() -> None:
    print("This program calculates the sum of all amicable numbers below a given limit.")
    limit = inputTaker("Enter the upper limit (exclusive) for checking amicable pairs: ")

    amicables: set[int] = set()
    for i in range(1, limit):
        pair = amicable_pair(i)
        if pair:
            amicables.update(pair)

    amicable_sum = sum(x for x in amicables if x < limit)
    print(f"The sum of all amicable numbers below {limit} is: {amicable_sum}")


if __name__ == "__main__":
    main()
