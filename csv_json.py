
import os
import csv
import json
import requests

print("=" * 60)
print("FILE CRUD, CSV, JSON AND WEB API - COMPLETE PROGRAM")
print("=" * 60)


# =========================================================
# TASK 1: FILE CRUD OPERATIONS + CSV READER
# =========================================================

print("\nTASK 1: FILE CRUD OPERATIONS")

filename = "student.txt"

# CREATE / WRITE
with open(filename, "w", encoding="utf-8") as file:
    file.write("Python\nJava\nSQL\n")

# READ
with open(filename, "r", encoding="utf-8") as file:
    print("Original file content:")
    print(file.read())

# UPDATE / APPEND
with open(filename, "a", encoding="utf-8") as file:
    file.write("HTML\n")

with open(filename, "r", encoding="utf-8") as file:
    print("Updated file content:")
    print(file.read())

print("\nCSV READER")

with open("students.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["name", "age"])
    writer.writerow(["Ravi", 22])
    writer.writerow(["Anu", 21])
    writer.writerow(["Kiran", 23])

with open("students.csv", "r", newline="", encoding="utf-8") as file:
    csv_reader = csv.reader(file)

    header = next(csv_reader)
    print("Header:", header)

    for row in csv_reader:
        print("Row:", row)


# =========================================================
# TASK 2: CSV WRITER - writerow() AND newline=''
# =========================================================

print("\nTASK 2: CSV WRITING")

with open("daily_tokens.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow(["day", "tokens_used"])
    writer.writerow(["Monday", 1200])
    writer.writerow(["Tuesday", 1500])
    writer.writerow(["Wednesday", 1800])

print("CSV header and rows written successfully.")

# newline='' prevents unwanted blank lines
# on operating systems that perform newline translation.


# =========================================================
# TASK 3: BATCH CSV WRITING + TEXT TO CSV CONVERSION
# =========================================================

print("\nTASK 3: BATCH CSV WRITING")
model_data = [
    ["Model-A", 0.95, 1.2, 1500],
    ["Model-B", 0.92, 1.5, 1800],
    ["Model-C", 0.97, 1.1, 1300]
]
with open("model_performance.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["model", "accuracy", "response_time", "tokens"])
    writer.writerows(model_data)
print("Multiple model records written using writerows().")

# TEXT TO CSV CONVERSION
with open("input_data.txt", "w", encoding="utf-8") as file:
    file.write("Ravi,22,Python\n")
    file.write("Anu,21,Java\n")
    file.write("Kiran,23,SQL\n")
rows = []
with open("input_data.txt", "r", encoding="utf-8") as file:
    for line in file:
        values = line.strip().split(",")
        rows.append(values)

with open("converted_data.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(rows)

print("Text file converted into CSV successfully.")


# =========================================================
# TASK 4: JSON DATA ARCHITECTURE + json.load()
# =========================================================

print("\nTASK 4: JSON FILE READING")

config_data = {
    "default_parameters": {
        "temperature": 0.7,
        "max_tokens": 1000
    },
    "user_prompts": {
        "welcome_message": "Welcome!",
        "farewell_message": "Goodbye!"
    },
    "active": True,
    "version": 1
}

# Create JSON file
with open("config.json", "w", encoding="utf-8") as file:
    json.dump(config_data, file, indent=4)

# Read JSON file
with open("config.json", "r", encoding="utf-8") as file:
    config = json.load(file)
print("Loaded JSON:", config)
print("Data type:", type(config))

# Access nested dictionary values
temperature = config["default_parameters"]["temperature"]
farewell_message = config["user_prompts"]["farewell_message"]
print("Temperature:", temperature)
print("Farewell message:", farewell_message)


# =========================================================
# TASK 5: WEB API REQUESTS + RESPONSE PARSING
# =========================================================

print("\nTASK 5: WEB API REQUESTS")
url = "https://jsonplaceholder.typicode.com/posts"
try:
    response = requests.get(url, timeout=15)
    print("HTTP Status Code:", response.status_code)
    response.raise_for_status()

    # METHOD A: Parse response text using json.loads()
    data_from_text = json.loads(response.text)

    print("\nUsing json.loads(response.text):")
    print("First Post ID:", data_from_text[0]["id"])
    print("First Post Title:", data_from_text[0]["title"])

    # METHOD B: Parse directly using response.json()
    data = response.json()
    print("\nUsing response.json():")
    print("First Post ID:", data[0]["id"])
    print("First Post Title:", data[0]["title"])

    # Traverse list of dictionaries
    print("\nFirst Five Posts:")
    for post in data[:5]:
        print("ID:", post["id"])
        print("Title:", post["title"])
        print("-" * 30)
except requests.exceptions.Timeout:
    print("Request timed out.")
except requests.exceptions.HTTPError as error:
    print("HTTP error:", error)
except requests.exceptions.RequestException as error:
    print("Network error:", error)
except json.JSONDecodeError:
    print("Invalid JSON response.")


# =========================================================
# TASK 6: HTTP STATUS CODE CATEGORIZATION
# =========================================================

print("\nTASK 6: HTTP STATUS CODE ANALYSIS")


def explain_status_code(status_code):
    if 200 <= status_code <= 299:
        print(status_code, "- SUCCESS")
        if status_code == 200:
            print("OK: Request succeeded.")
        elif status_code == 201:
            print("Created: Resource successfully created.")
        elif status_code == 204:
            print("No Content: Request succeeded without response body.")
    elif 300 <= status_code <= 399:
        print(status_code, "- REDIRECTION")
        if status_code == 301:
            print("Moved Permanently: URL permanently changed.")
        elif status_code == 302:
            print("Found: Temporary redirection.")
    elif 400 <= status_code <= 499:
        print(status_code, "- CLIENT ERROR")
        client_errors = {
            400: "Bad Request: Invalid request.",
            401: "Unauthorized: Authentication required.",
            403: "Forbidden: Permission denied.",
            404: "Not Found: Resource does not exist.",
            405: "Method Not Allowed: Incorrect HTTP method.",
            429: "Too Many Requests: Rate limit exceeded."
        }
        print(client_errors.get(status_code, "Other client error."))
    elif 500 <= status_code <= 599:
        print(status_code, "- SERVER ERROR")
        server_errors = {
            500: "Internal Server Error: Server encountered an error.",
            502: "Bad Gateway: Invalid upstream response.",
            503: "Service Unavailable: Server is down or overloaded."
        }
        print(server_errors.get(status_code, "Other server error."))
    else:
        print(status_code, "- Unknown status code.")

# Test common HTTP status codes
status_codes = [
    200, 201, 204,
    301, 302,
    400, 401, 403, 404, 405, 429,
    500, 502, 503
]
for code in status_codes:
    explain_status_code(code)
    print("-" * 40)

