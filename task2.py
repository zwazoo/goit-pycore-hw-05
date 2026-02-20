import re
from typing import Callable, Generator

def generator_numbers(text: str) -> Generator[float, None, None]:
    """
    Generates numbers from a string. Extracts real numbers separated by spaces.
    """
    numbers = re.findall(r'\d+\.\d+', text)
    for number in numbers:
        yield float(number)

def sum_profit(text: str, func: Callable[[str], Generator[float, None, None]]) -> float:
    """
    Calculates the sum of profits from a string using a generator function.
    """
    return sum(func(text))

text = "Загальний дохід працівника складається з декількох частин: 1000.01 як основний дохід, доповнений додатковими надходженнями 27.45 і 324.00 доларів."
total_income = sum_profit(text, generator_numbers)
print(f"Загальний дохід: {total_income}")

# Assert tests
assert list(generator_numbers(text)) == [1000.01, 27.45, 324.00], "Generator did not extract correct numbers"