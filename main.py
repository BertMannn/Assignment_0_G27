import numpy as np


def main() -> None:
    """Prints a message"""
    print("Hello from oop-assignment-0-group-27!")


def add_two_integer_lists(a: list[int], b: list[int]) -> None:
    """Combines two lists of integers into a single list"""
    arr = np.array(a) + np.array(b)
    print(f"My added array: {arr}")


if __name__ == "__main__":
    add_two_integer_lists([1, 2, 3], [4, 5, 6])
    main()
