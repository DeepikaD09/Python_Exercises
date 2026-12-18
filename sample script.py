file_obj = None

try:
    file_obj = open("sample.txt", "r", encoding="utf-8")
    content = file_obj.read()

    value = -5
    if value < 0:
        raise ValueError("The value cannot be negative.")

except FileNotFoundError:
    print("Error: sample.txt was not found.")

except ValueError as error:
    print(f"Validation error: {error}")

except OSError as error:
    print(f"File operation failed: {error}")

else:
    print("File opened and processed successfully.")
    print(content)

finally:
    if file_obj is not None and not file_obj.closed:
        file_obj.close()
        print("File closed.")

    print("Cleanup completed.")