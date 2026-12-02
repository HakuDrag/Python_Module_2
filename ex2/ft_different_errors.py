def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        int("abc")
    elif operation_number == 1:
        _ = 1 / 0
    elif operation_number == 2:
        open("open/file")
    elif operation_number == 3:
        _ = "abc" + 1  # type: ignore[operator]
    else:
        print("Operation completed successfully")


def test_error_types() -> None:
    print("=== Garden Error Types Demo ===\n")
    for i in (0, 1, 2, 3, 4):
        print(f"Testing operation {i}...")
        try:
            garden_operations(i)
        except ValueError as err:
            print(f"Caught ValueError: {err}")
        except ZeroDivisionError as err:
            print(f"Caught ZeroDivisionError: {err}")
        except FileNotFoundError as err:
            print(f"Caught FileNotFoundError: {err}")
        except TypeError as err:
            print(f"Caught TypeError: {err}")

    print("\nAll tests completed - program didn't crash!")


if __name__ == "__main__":
    test_error_types()
