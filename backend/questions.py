from fractions import Fraction
from random import choice, randint


def addition(n):
    a, b = randint(1, n), randint(1, n)
    return f"{a} + {b}", a + b


def subtraction(n):
    a, b = randint(1, n), randint(1, n)
    a, b = max(a, b), min(a, b)
    return f"{a} - {b}", a - b


def multiplication(n):
    a, b = randint(1, n), randint(1, 12)
    return f"{a} × {b}", a * b


def division(n):
    b, result = randint(2, 12), randint(1, n)
    return f"{b * result} ÷ {b}", result


def add_sub(n):
    return choice([addition, subtraction])(n)


def mult_div(n):
    return choice([multiplication, division])(n)


def mixed(n):
    a, b, c = randint(1, n), randint(1, 12), randint(1, 12)
    return f"{a} + {b} × {c}", a + b * c


def square_root(n):
    r = randint(2, min(n, 30))
    return f"√{r * r}", r


def cube_root(n):
    r = randint(2, min(n, 12))
    return f"∛{r ** 3}", r


def exponent(n):
    a, p = randint(2, min(n, 15)), randint(2, 3)
    return f"{a} ^ {p}", a ** p


def fraction_to_percent(n):
    d = choice([2, 4, 5, 10, 20, 25])
    a = randint(1, d - 1)
    return f"{a}/{d} = ?%", a * 100 // d


def percent_to_fraction(n):
    p = choice([10, 20, 25, 40, 50, 60, 75, 80])
    return f"{p}% as a fraction", Fraction(p, 100)


def percent_of(n):
    p, base = choice([5, 10, 20, 25, 50, 75]), 20 * randint(1, n)
    return f"{p}% of {base}", p * base // 100


GENERATORS = {
    "addition": addition,
    "subtraction": subtraction,
    "multiplication": multiplication,
    "division": division,
    "add-sub": add_sub,
    "mult-div": mult_div,
    "mixed": mixed,
    "square-root": square_root,
    "cube-root": cube_root,
    "exponent": exponent,
    "fraction-to-percent": fraction_to_percent,
    "percent-to-fraction": percent_to_fraction,
    "percent-of": percent_of,
}
