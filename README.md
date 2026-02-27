# Python Practice Questions

This repository contains Python practice questions covering various topics including:
- Q1: *args and **kwargs
- Q2: Variable Scope (LEGB Rule)
- Q3: String Parsing (Word Frequency Counter)
- Q4: Application Structure (Mini Data Pipeline)
- Q5: Debugging
- Q6: OOP (Shopping Cart)
- Q7: Rate Limiter Decorator

## Project Structure

```
python202602/
├── src/                    # Source code implementations
│   ├── q1.py              # *args and **kwargs
│   ├── q2.py              # Variable scope
│   ├── q3.py              # String parsing
│   ├── q4.py              # Data pipeline
│   ├── q5.py              # Debugging exercise
│   ├── q6.py              # OOP shopping cart
│   └── q7.py              # Rate limiter decorator
├── tests/                 # Test files
│   ├── test_q1.py
│   ├── test_q2.py
│   ├── test_q3.py
│   ├── test_q4.py
│   ├── test_q5.py
│   ├── test_q6.py
│   └── test_q7.py
├── test.sh                # Test runner (Mac/Linux)
├── test.bat               # Test runner (Windows)
└── README.md
```

## Running Tests

### Test Runners

**Mac/Linux:**
```bash
./test.sh           # Run all tests (quiet)
./test.sh -v        # Run all tests (verbose)
```

**Windows:**
```cmd
test.bat           # Run all tests (quiet)
test.bat -v        # Run all tests (verbose)
```

### Using Python Directly

**Run all tests:**
```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

**Run a specific test file:**
```bash
python -m unittest tests.test_q1 -v
```

**Run a specific test class:**
```bash
python -m unittest tests.test_q1.TestArgsKwargs -v
```

**Run a specific test method:**
```bash
python -m unittest tests.test_q1.TestArgsKwargs.test_summarise_basic -v
```

### Individual Test Files

Each test file can also be run directly:
```bash
python tests/test_q1.py
python tests/test_q2.py
# etc.
```
