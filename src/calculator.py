"""A small, dependency-free arithmetic and stack utility library.

No I/O, no third-party dependencies -- every function here is a pure
computation over its arguments, deterministic and side-effect free.
"""


class CalculatorError(ValueError):
    """Raised for invalid input to any function in this module."""


def add(a, b):
    """Return a + b."""
    return a + b


def subtract(a, b):
    """Return a - b."""
    return a - b


def divide(a, b):
    """Return a / b.

    Raises:
        CalculatorError: if b is zero.
    """
    if b == 0:
        raise CalculatorError("division by zero")
    return a / b


def is_prime(n):
    """Return True if n is a prime number, False otherwise.

    Raises:
        CalculatorError: if n is negative.
    """
    if n < 0:
        raise CalculatorError("is_prime is undefined for negative numbers")
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for divisor in range(3, int(n**0.5) + 1, 2):
        if n % divisor == 0:
            return False
    return True


def factorial(n):
    """Return n! (n factorial).

    Raises:
        CalculatorError: if n is negative.
    """
    if n < 0:
        raise CalculatorError("factorial is undefined for negative numbers")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


class Stack:
    """A simple LIFO stack."""

    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        """Remove and return the top item.

        Raises:
            CalculatorError: if the stack is empty.
        """
        if not self._items:
            raise CalculatorError("pop from empty stack")
        return self._items.pop()

    def peek(self):
        """Return the top item without removing it.

        Raises:
            CalculatorError: if the stack is empty.
        """
        if not self._items:
            raise CalculatorError("peek from empty stack")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def __len__(self):
        return len(self._items)
