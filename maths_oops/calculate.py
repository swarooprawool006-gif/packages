from .basic import add, sub
from .Advance import mul, div

def calculate(a, b):
    return add(a, b), sub(a, b), mul(a, b), div(a, b)