class UnderAgeError(Exception):
    """Exception raised when age is below the allowed minimum."""
    def __init__(self, age: int) -> None:
        self.age = age
        self.years_under = 18 - age
        message = f"You are under age by {self.years_under} years."
        super().__init__(message)


class OverAgeError(Exception):
    """Exception raised when age is above the allowed maximum."""

    def __init__(self, age: int) -> None:
        self.age = age
        self.years_over = age - 40
        message = f"You are over age by {self.years_over} years."
        super().__init__(message)


def validate_age(age: int) -> None:
    """Validate the age and raise appropriate custom exceptions."""
    if age < 18:
        raise UnderAgeError(age)
    if age > 40:
        raise OverAgeError(age)


def main() -> None:
    """Main function to take input and validate age."""
    try:
        user_age = int(input("Enter your age: ").strip())
        validate_age(user_age)
    except ValueError:
        print("Invalid input. Please enter a valid integer.")
    except (UnderAgeError, OverAgeError) as exc:
        print(exc)
    else:
        print("Age is valid.")


if __name__ == "__main__":
    main()
