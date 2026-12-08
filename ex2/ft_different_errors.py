
def garden_operations(operation_number) -> None:
    if operation_number == 0:
        int('abc')
    elif operation_number == 1:
        10 / 0
    elif operation_number == 2:
        open("missing_file.txt")
    elif operation_number == 3:
        "Hello" + 10
    print("Operation completed successfully\n")


def test_error_types() -> None:
    print("Testing operation 0...")
    try:
        garden_operations(0)
    except ValueError as e:
        print(f"Caught ValueError: {e}")

    print("Testing operation 1...")
    try:
        garden_operations(1)
    except ZeroDivisionError as e:
        print(f"Caught ZeroDivisionError: {e}")

    print("Testing operation 2...")
    try:
        garden_operations(2)
    except FileNotFoundError as e:
        print(f"Caught FileNotFoundError: {e}")

    print("Testing operation 3...")
    try:
        garden_operations(3)
    except (ValueError,
            ZeroDivisionError,
            FileNotFoundError,
            TypeError
            ) as e:
        print(f"Caught TypeError: {e}")

    print("Testing operation 4...")
    garden_operations(4)

    print("All error types tested successfully!")


def ft_different_errors() -> None:
    print("=== Garden Error Types Demo ===")
    test_error_types()


if __name__ == "__main__":
    ft_different_errors()
