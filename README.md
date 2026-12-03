# PRODIGY_CS_03
# Task 03: Password Complexity Checker

A Python command-line tool that displays strong password guidelines upfront, evaluates password strength against complexity rules, gives targeted feedback, and lets users retry until all criteria are met.

## Overview
- Prints strong password requirements before prompting for input.
- Checks password length (minimum 8 characters, 12+ recommended), uppercase letters, lowercase letters, digits, and special characters.
- Rates the password as Weak, Moderate, or Strong and lists missing criteria.
- Loops to let users try again until they enter a strong password or type exit to quit.

## Prerequisites
- Python 3 (uses only the built-in string module; no external libraries required).

## How to Run
Run the script from your terminal:

python password_checker.py

Review the displayed password guidelines, enter a test password when prompted, and follow the feedback until all complexity checks pass (or enter exit to quit).
