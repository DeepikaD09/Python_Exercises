
import csv
import json
import requests


# ==========================================================
# TASK 1: CSV, JSON AND WEB API OPERATIONS
# ==========================================================

print("\n========== TASK 1: CSV, JSON AND WEB API ==========")

with open("employees.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["name", "role", "experience"])
    writer.writerow(["Ravi", "Python Developer", 3])
    writer.writerow(["Anu", "Cloud Engineer", 5])
    writer.writerow(["Kiran", "AI Engineer", 2])
print("CSV file created successfully.")
config_data = {
    "application": "AI Agent",
    "default_parameters": {
        "temperature": 0.7,
        "max_tokens": 1000
    },
    "active": True
}
# Create local JSON configuration file
with open("config.json", "w", encoding="utf-8") as file:
    json.dump(config_data, file, indent=4)
# Load JSON file into Python dictionary
with open("config.json", "r", encoding="utf-8") as file:
    config = json.load(file)
print("\nJSON Configuration:")
print(config)
print("Python data type:", type(config))
print("Temperature:", config["default_parameters"]["temperature"])
url = "https://jsonplaceholder.typicode.com/posts"
try:
    response = requests.get(url, timeout=15)
    response.raise_for_status()
    data_from_text = json.loads(response.text)
    print("\nAPI using json.loads():")
    print("First Post:", data_from_text[0]["title"])
    data = response.json()
    print("\nAPI using response.json():")
    for post in data[:3]:
        print("ID:", post["id"])
        print("Title:", post["title"])
except requests.exceptions.RequestException as e:
    print("API request failed:", e)
except json.JSONDecodeError as e:
    print("Invalid JSON response:", e)


# ==========================================================
# TASK 2: INDUSTRY CONTEXT, AI AGENTS AND CLOUD
# ==========================================================

print("\n========== TASK 2: IT INDUSTRY AND AI AGENTS ==========")

# Example representation of modern IT infrastructure skills

it_skills = {
    "System Administrator": [
        "Linux",
        "Networking",
        "Python Automation",
        "Cloud Infrastructure"
    ],
    "Infrastructure Engineer": [
        "Docker",
        "Kubernetes",
        "AWS",
        "Python Development"
    ],
    "AI Agent Developer": [
        "Python",
        "LLM APIs",
        "Agent Frameworks",
        "Cloud Deployment"
    ]
}
print("\nModern IT Skills:")
for role, skills in it_skills.items():
    print(role, ":", ", ".join(skills))
# Example AI agent deployment platform comparison

platforms = {
    "Container Deployment": [
        "Docker",
        "Kubernetes",
        "AWS ECS"
    ],
    "AI Agent Deployment": [
        "AWS Bedrock AgentCore",
        "Agent Frameworks",
        "Cloud Runtime",
        "Monitoring and Security"
    ]
}

print("\nDeployment Platform Comparison:")

for category, tools in platforms.items():
    print(category, ":", ", ".join(tools))

print("""
Industry Context:
1. Python helps IT professionals automate infrastructure.
2. Python is used for APIs, cloud automation and AI applications.
3. Docker packages applications into containers.
4. Kubernetes and AWS ECS help deploy and manage containers.
5. AI agent platforms provide infrastructure to deploy, secure,
   monitor and manage AI agents.
""")

# Note: This section demonstrates the concepts as Python data.
# It does not deploy an actual AWS container or AI agent.


# ==========================================================
# TASK 3: SYNTAX ERRORS VS RUNTIME ERRORS
# ==========================================================

print("\n========== TASK 3: ERROR CLASSIFICATION ==========")

# ---------------- SYNTAX ERROR ----------------

print("""
SYNTAX ERRORS:
- Occur when Python code violates language syntax.
- IDEs such as PyCharm, VS Code and Cursor can identify
  many syntax problems during development.
- Examples include incorrect indentation and missing
  parentheses or colons.

Example of correct function call:
print("Hello Python")

Example of correct indentation:
if True:
    print("Correct indentation")
""")

# Incorrect syntax examples (kept as comments):
# if True:
# print("Indentation error")
#
# print "Hello Python"  # Missing parentheses in Python 3


# ---------------- RUNTIME ERRORS ----------------

print("Runtime Error Examples:")

# Example 1: Division by zero
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Runtime Error: Cannot divide by zero.")

# Example 2: Opening a non-existent file
try:
    with open("unknown_file.txt", "r") as file:
        print(file.read())
except FileNotFoundError:
    print("Runtime Error: File does not exist.")


# ==========================================================
# TASK 4: EXCEPTION HANDLING USING TRY AND EXCEPT
# ==========================================================

print("\n========== TASK 4: TRY AND EXCEPT ==========")

# Example 1: FileNotFoundError
try:
    with open("missing_file.txt", "r", encoding="utf-8") as file:
        content = file.read()
        print(content)

except FileNotFoundError as e:
    print("Custom Message: Requested file was not found.")

try:
    numerator = 100
    denominator = 0

    result = numerator / denominator
    print("Result:", result)

except ZeroDivisionError as e:
    print("Custom Message: Denominator cannot be zero.")

try:
    number = int("Python")

except Exception as e:
    print("Unexpected Error: Please enter valid data.")
    print("Technical details:", e)


# ==========================================================
# TASK 5: RESOURCE CLEANUP USING FINALLY
# ==========================================================

print("\n========== TASK 5: FINALLY BLOCK ==========")

file = None

try:
    # Open a file
    file = open("cleanup_demo.txt", "w", encoding="utf-8")

    file.write("Python resource cleanup example.")

    print("File operation completed.")

except Exception as e:
    print("File operation failed:", e)

finally:
    # This block executes whether an exception occurs or not
    if file is not None and not file.closed:
        file.close()
        print("File closed successfully.")

    print("Finally block executed.")


# ==========================================================
# TASK 6: ELSE BLOCK AND EXCEPTION ORDERING
# ==========================================================

print("\n========== TASK 6: ELSE AND EXCEPTION ORDERING ==========")

try:
    numerator = 100
    denominator = 5
    result = numerator / denominator
except FileNotFoundError as e:
    print("File Error:", e)
except ZeroDivisionError as e:
    print("Division Error:", e)
except Exception as e:
    print("Unexpected Error:", e)
else:
    print("Operation successful!")
    print("Division Result:", result)
finally:
    print("Execution completed.")
print("\nException Ordering Rules:")
try:
    number = int("ABC")
except ValueError as e:
    print("Specific Exception: Invalid number.")
except Exception as e:
    print("Generic Exception:", e)

# Correct order:
# 1. Specific exceptions first.
# 2. Generic Exception last.
#
# If Exception comes first, it catches all ordinary
# exceptions and the specific handlers become unreachable.


# ==========================================================
# FINAL OUTPUT
# ==========================================================

print("\n========================================")
print("ALL SIX TASKS COMPLETED SUCCESSFULLY!")
print("========================================")
