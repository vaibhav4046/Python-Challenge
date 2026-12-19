# 1. Provide the sum of the following variables

num10 = 10
string8 = '8'
one = 1

# string8 is a str, so it must be converted explicitly; int + str raises TypeError.
total = num10 + int(string8) + one



# 2. Write a loop that will print only numbers divisible by 3 between 20 - 100


def multiples_between(divisor: int, start: int, stop: int) -> list[int]:
    """Return multiples of `divisor` in [start, stop].

    Jump straight to the first multiple and step by `divisor`, so we do
    O((stop - start) / divisor) work instead of testing every integer.
    """
    if divisor <= 0:
        raise ValueError("divisor must be positive")
    first = start + (-start) % divisor
    return list(range(first, stop + 1, divisor))



# 3. Find the class average given the following test scores

scores = [88, 84, 100, 92, 70, 76, 76, 84, 86, 98]


def average(values: list[float]) -> float:
    """Arithmetic mean. Raises ValueError on empty input. O(n)."""
    if not values:
        raise ValueError("cannot average an empty list")
    return sum(values) / len(values)


def main() -> None:
    print(f"Sum: {total}")
    for n in multiples_between(3, 20, 100):
        print(n)
    print(f"Class average: {average(scores)}")


if __name__ == "__main__":
    main()
