"""
Palindrome Number Checker
Checks whether a given integer reads the same forward and backward.
"""


def is_palindrome(number: int) -> bool:
    """Return True if the integer is a palindrome, False otherwise."""
    if number < 0:
        return False

    original = number
    reversed_num = 0

    while number > 0:
        digit = number % 10
        reversed_num = (reversed_num * 10) + digit
        number //= 10

    return original == reversed_num


def main() -> None:
    try:
        user_input = int(input("Enter an integer: "))
        if is_palindrome(user_input):
            print(f"{user_input} is a palindrome number.")
        else:
            print(f"{user_input} is not a palindrome number.")
    except ValueError:
        print("Invalid input. Please enter a whole number.")


if __name__ == "__main__":
    main()
