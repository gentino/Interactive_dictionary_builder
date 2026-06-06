# Interactive Dictionary Builder

## Overview

Interactive Dictionary Builder is a simple Python console application that allows users to create a dictionary dynamically through keyboard input.

The program collects entries for two separate lists:

* A list of dictionary keys
* A list of dictionary values

After validating that both lists contain the same number of items, the application combines them into a dictionary and displays the result.

---

## Features

* Interactive command-line interface
* User-friendly input prompts
* Automatic whitespace removal using `strip()`
* Validation to ensure keys and values match in quantity
* Loading animation during dictionary generation
* Dynamic dictionary creation
* Clean and beginner-friendly Python implementation

---

## How It Works

### Step 1: Populate Key List

The user enters items that will become dictionary keys.

Example:

```text
Enter a key: name
Enter a key: age
Enter a key: city
```

---

### Step 2: Populate Value List

The user enters items that will become dictionary values.

Example:

```text
Enter a value: Miracle
Enter a value: 25
Enter a value: Lagos
```

---

### Step 3: Validation

The program checks whether both lists contain the same number of elements.

```python
if len(dictionary_keys) != len(dictionary_values):
```

If the lengths do not match, dictionary creation is aborted.

---

### Step 4: Dictionary Generation

The program pairs each key with its corresponding value.

Example:

```python
{
    "name": "Miracle",
    "age": "25",
    "city": "Lagos"
}
```

---

## Project Structure

```text
interactive-dictionary-builder/
│
├── dictionary_builder.py
└── README.md
```

---

## Requirements

* Python 3.7+
* Standard Python Library

No external packages are required.

---

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/interactive-dictionary-builder.git
```

Navigate into the project directory:

```bash
cd interactive-dictionary-builder
```

---

## Usage

Run the application:

```bash
python dictionary_builder.py
```

Follow the on-screen prompts to enter keys and values.

---

## Sample Execution

```text
Populate Key List

Enter a key: name
Are you through? (yes/no): no

Enter a key: age
Are you through? (yes/no): yes

Populate Value List

Enter a value: Miracle
Are you through? (yes/no): no

Enter a value: 25
Are you through? (yes/no): yes

Lengths match. Generating dictionary...

Generated Dictionary:
{'name': 'Miracle', 'age': '25'}
```

---

## Author

**Onukwube Miracle Obike**

Enterprise Python Cohort 3

---

## License

This project is open-source and available for educational and learning purposes.
