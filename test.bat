@echo off
REM Test runner for Windows
python -m unittest discover -s tests -p "test_*.py" %*
