def input_temperature(temp_str: str) -> int:
    temp_num = int(temp_str)
    if temp_num < 0:
        raise ValueError(f"{temp_num}°C is too cold for plants (min 0°C)")
    elif temp_num > 40:
        raise ValueError(f"{temp_num}°C is too hot for plants (max 40°C)")

    return temp_num


def test_temperature() -> None:
    print("Input data is '25'")
    try:
        valid_input = input_temperature("25")
        print(f"Temperature is now {valid_input}°C\n")
    except ValueError as e:
        print(f"Caught input_temperature error: {e}\n")

    print("Input data is 'abc'")
    try:
        input_temperature("abc")
    except ValueError as e:
        print(f"Caught input_temperature error: {e}\n")

    print("Input data is '100'")
    try:
        input_temperature("100")
    except ValueError as e:
        print(f"Caught input_temperature error: {e}\n")

    print("Input data is '-50'")
    try:
        input_temperature("-50")
    except ValueError as e:
        print(f"Caught input_temperature error: {e}\n")

    print("All tests completed - program didn't crash!")


def ft_raise_exception() -> None:
    print("=== Garden Temperature ===\n")
    test_temperature()


if __name__ == "__main__":
    ft_raise_exception()
