
# Standard Mutable Set
set_x = {1, 2, 3}

print("Standard Set:", set_x)

# Adding an element
set_x.add(4)
print("After add():", set_x)

# Removing an element
set_x.remove(2)
print("After remove():", set_x)

# Frozen Set with duplicate elements
my_list = [1, 2, 2, 3, 3, 4, 4]

frozen_x = frozenset(my_list)

print("Frozen Set:", frozen_x)

# Trying to modify frozenset
try:
    frozen_x.add(5)
except AttributeError as e:
    print("Add Error:", e)

try:
    frozen_x.remove(1)
except AttributeError as e:
    print("Remove Error:", e)

    # Dictionary declaration with different key types
    model_config = {
        "model_name": "GPT4",
        1: "version_1",
        True: "active",
        (1, 2): "coordinates"
    }

    print("Model Configuration:", model_config)

    # Attempting to use a list as a dictionary key
    try:
        invalid_dict = {[1, 2]: "invalid"}
    except TypeError as e:
        print("Error:", e)







# Dictionary declaration
hyperparameters = {
    "learning_rate": 0.01,
    "dropout_rate": 0.23,
    "optimizer": "adam"
}

# Accessing an existing key
print("Optimizer:", hyperparameters["optimizer"])

# Accessing a missing key
try:
    print(hyperparameters["dropout"])
except KeyError as e:
    print("Key Error:", e)

# Safe fetching using get()
print("Safe Fetch:", hyperparameters.get("dropout", "Key not found"))

# Fetching an existing key using get()
print("Existing Value:", hyperparameters.get("dropout_rate", "Key not found"))

# Duplicate key assignment / overwriting
hyperparameters["dropout_rate"] = 0.3
print("First Update:", hyperparameters)

hyperparameters["dropout_rate"] = 0.6
print("Second Update:", hyperparameters)





# Nested Dictionary
pipeline_config = {
    "GPT4": {
        "layers": 96,
        "parameters": "1.76T",
        "attention_heads": 96
    },

    "BERT": {
        "layers": 12,
        "parameters": "340M",
        "attention_heads": 12
    },

    "Opus4": {
        "layers": 80,
        "parameters": "Unknown",
        "attention_heads": 64
    }
}

print("Complete Pipeline Configuration:")
print(pipeline_config)

# Extracting BERT parameters
print("BERT Parameters:",
      pipeline_config["BERT"]["parameters"])

# Extracting GPT4 layers
print("GPT4 Layers:",
      pipeline_config["GPT4"]["layers"])






# Original Dictionary
model_params = {
    "learning_rate": 0.01,
    "epochs": 50,
    "batch_size": 32
}

# Direct Assignment
shared_params = model_params
shared_params["epochs"] = 100
print("Original After Assignment:", model_params)
print("Shared Parameters:", shared_params)
# Shallow Copy
safe_params = model_params.copy()
# Clearing original dictionary
model_params.clear()
print("Original After Clear:", model_params)
print("Safe Copy:", safe_params)
# Dictionary Merging
base_config = {
    "epochs": 50,
    "batch_size": 32,
    "optimizer": "adam"
}
version_config = {
    "epochs": 100,
    "learning_rate": 0.001
}
base_config.update(version_config)
print("Merged Configuration:", base_config)



# Dictionary declaration
config = {
    "model": "GPT4",
    "batch_size": 32,
    "learning_rate": 0.01,
    "optimizer": "adam"
}

# Keys, Values and Items
print("Keys:", config.keys())
print("Values:", config.values())
print("Items:", config.items())

# Iteration using tuple unpacking
print("\nKey-Value Pairs:")

for key, value in config.items():
    print(key, ":", value)

# Membership checking
if "batch_size" in config.keys():
    print("batch_size key exists")

if 32 in config.values():
    print("32 value exists")

# Two dictionaries
config_a = {
    "model": "GPT4",
    "epochs": 50,
    "batch_size": 32
}

config_b = {
    "model": "BERT",
    "learning_rate": 0.01,
    "epochs": 100
}

# Set Intersection
print("Common Keys:", config_a.keys() & config_b.keys())

# Set Union
print("All Unique Keys:", config_a.keys() | config_b.keys())











# Dictionary declaration
data = {
    "name": "John",
    "age": 25,
    "city": "Hyderabad",
    "salary": 30000
}
print("Original Dictionary:", data)

# Targeted removal using pop()
removed_value = data.pop("age")

print("Removed Age:", removed_value)
print("After pop():", data)

# pop() without arguments
try:
    data.pop()
except TypeError as e:
    print("Pop Error:", e)

# Last inserted item removal
removed_item = data.popitem()

print("Removed Last Item:", removed_item)
print("After popitem():", data)

# Clearing entire dictionary
data.clear()

print("After clear():", data)
