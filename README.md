# Module 3 - Calculator Application

A simple calculator application with basic arithmetic operations, uses OOP for operations.

## Project Structure

```
.
├── .github/
│   └── workflows/
│       └── tests.yml          # GitHub Actions workflow
├── .gitignore                 # Git ignore file
├── .pytest_cache/            # Pytest cache directory
├── README.md                  # This file
├── app/
│   ├── __init__.py           # App package initialization
│   ├── calculator/
│   │   ├── __init__.py       # Calculator package initialization
│   │   └── calculator.py      # Main calculator REPL file
│   └── operations/
│       ├── __init__.py       # Operations package initialization
│       └── operations.py      # Operations class with static methods
├── requirements.txt           # Python dependencies
└── tests/
    ├── __init__.py           # Test package initialization
    ├── test_calculator.py     # Tests for calculator functionality
    └── test_operations.py     # Tests for operations class
```

## Running the Application

```bash
cd module3
python app/calculator/calculator.py
```

