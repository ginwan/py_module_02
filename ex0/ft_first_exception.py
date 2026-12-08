
def input_temperature(temp_str: str) -> int:
    temp_num = int(temp_str)
    return temp_num


def test_temperature() -> None:
    try:
        valid_input = input_temperature("25")
        print("Input data is '25'")
        print(f"Temperature is now {valid_input}°C\n")
    except ValueError as e:
        print(f"Caught input_temperature error: {e}\n")
    try:
        input_temperature("abc")
    except ValueError as e:
        print("Input data is 'abc'")
        print(f"Caught input_temperature error: {e}\n")
    print("All tests completed - program didn't crash!")


def ft_first_exception() -> None:
    print("=== Garden Temperature ===\n")
    test_temperature()


if __name__ == "__main__":
    ft_first_exception()
