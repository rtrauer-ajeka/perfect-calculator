"""CLI entrypoint -- demonstrates the library, not itself a coverage target
(entrypoint-shaped files are conventionally excluded from what test-project
measures, see its own Phase 1)."""
from calculator import add, divide, factorial, is_prime


def main():
    print("2 + 3 =", add(2, 3))
    print("10 / 2 =", divide(10, 2))
    print("5! =", factorial(5))
    print("is 17 prime?", is_prime(17))


if __name__ == "__main__":
    main()
