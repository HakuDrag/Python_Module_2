def input_temperature(temp_str: str) -> int:
    print(f"Input data is '{temp_str}'")
    temp_int = int(temp_str)
    if temp_int > 40:
        raise ValueError(f"{temp_int}°C is too hot for plants (max 40°C)")
    elif temp_int < 0:
        raise ValueError(f"{temp_int}°C is too cold for plants (min 0°C)")
    else:
        print(f"Temperature is now {temp_int}°C")
    return temp_int


def test_temperature() -> None:
    print("=== Garden Temperature Checker ===\n")
    input_temperature("25")
    try:
        input_temperature("abc")
    except ValueError as err:
        print(f"Caught input_temperature error: {err}")
    print("\nAll tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()
