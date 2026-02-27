#!/bin/bash
# Test runner for Mac/Linux
python -m unittest discover -s tests -p "test_*.py" "$@"
