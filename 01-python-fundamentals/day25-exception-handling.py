# Day 25 - Python Fundamentals: Exception Handling (Comprehensive)
#
# Topic: Exception Handling
#
# This file continues from Day 12 (basic try/except/else/finally with safe_divide
# and convert_to_integer). Day 25 goes deeper and covers ALL ten core exception
# topics, plus a practical beginner-friendly application.
#
# If you have not reviewed Day 12 yet, start with
# 01-python-fundamentals/day12-exception-handling.py.
#
# ==============================================================================
# 1. WHAT ARE EXCEPTIONS IN PYTHON?
# ==============================================================================
# An exception is an error that happens while a Python program is RUNNING.
# It disrupts the normal flow of the program. If the exception is not handled,
# the program crashes and prints an error message (called a traceback).
#
# Examples of exceptions:
# - Dividing a number by zero -> ZeroDivisionError
# - Converting "abc" to an integer -> ValueError
# - Accessing a list index that does not exist -> IndexError
# - Opening a file that does not exist -> FileNotFoundError

# ==============================================================================
# 2. SYNTAX ERRORS vs RUNTIME EXCEPTIONS
# ==============================================================================
# |                        | Syntax Error                      | Runtime Exception             |
# |------------------------|-----------------------------------|-------------------------------|
# | When it is found       | When Python reads the code        | While the program is running  |
# |                        | (before running)                  |                               |
# | Example                | Missing colon, unmatched bracket  | Dividing by zero at runtime   |
# | Can the program run?   | No — Python refuses to start      | Yes — until it hits the error |
# | Fix by                 | Correcting the code               | Adding exception handling     |
#
# ==============================================================================
# 3. WHY EXCEPTION HANDLING IS IMPORTANT
# ==============================================================================
# Without exception handling, a single unexpected input (for example, a user
# typing text instead of a number) crashes the whole program. Exception handling
# lets us:
#
# - Catch errors before they crash the program.
# - Show the user a clear, friendly message instead of a scary traceback.
# - Keep the program running so other work can continue.
# - Perform cleanup (close files, release resources) even when an error occurs.
#
# ==============================================================================
# 4. TRY AND EXCEPT
# ==============================================================================
# The try block contains code that MIGHT raise an exception.
# The except block contains code that runs ONLY if a specific exception happens.
#
#     try:
#         # Code that might fail
#         result = 10 / 0
#     except ZeroDivisionError:
#         # Runs only if ZeroDivisionError occurs
#         print("Cannot divide by zero!")

# ==============================================================================
# 5. HANDLING MULTIPLE EXCEPTION TYPES
# ==============================================================================
# You can have several except blocks, one for each exception type. Python checks
# them in order and runs the first one that matches.
#
#     try:
#         # Some risky code
#     except ValueError:
#         # Handles invalid value errors
#     except ZeroDivisionError:
#         # Handles division by zero
#     except FileNotFoundError:
#         # Handles missing files
#
# ==============================================================================
# 6. USING else WITH TRY-EXCEPT
# ==============================================================================
# The else block runs ONLY when NO exception occurred in the try block.
# It is useful for code that should run only on success.
#
#     try:
#         result = 10 / 2
#     except ZeroDivisionError:
#         print("Division by zero!")
#     else:
#         print(f"Success! Result is {result}")  # Runs only if no error
#
# ==============================================================================
# 7. USING finally
# ==============================================================================
# The finally block ALWAYS runs, whether an exception occurred or not.
# It is commonly used for cleanup, such as closing files or network connections.
#
#     try:
#         f = open("data.txt")
#         # Work with the file
#     except FileNotFoundError:
#         print("File not found.")
#     finally:
#         f.close()   # Always runs — file gets closed either way
#
# ==============================================================================
# 8. RAISING EXCEPTIONS USING raise
# ==============================================================================
# You can deliberately raise an exception using the raise keyword. This is useful
# for validating input and stopping execution when something is wrong.
#
#     def withdraw(balance, amount):
#         if amount < 0:
#             raise ValueError("Amount cannot be negative.")
#         if amount > balance:
#             raise ValueError("Insufficient funds.")
#         return balance - amount

# ==============================================================================
# 9. COMMON EXCEPTIONS
# ==============================================================================
# - ValueError:     A function receives an argument of the right type but wrong
#                   value. Example: int("abc") — "abc" is a string, but not a
#                   valid integer.
# - TypeError:      An operation is applied to an object of the wrong type.
#                   Example: "hello" + 5 — you cannot add a string and an int.
# - ZeroDivisionError: Division or modulo by zero. Example: 10 / 0.
# - IndexError:     Accessing a list index that does not exist.
#                   Example: my_list[5] when my_list has only 3 items.
# - KeyError:       Accessing a dictionary key that does not exist.
#                   Example: my_dict["missing"] when "missing" is not a key.
# - FileNotFoundError: Trying to open a file that does not exist.
#
# ==============================================================================
# 10. CREATING CUSTOM EXCEPTIONS
# ==============================================================================
# You can create your own exception class by inheriting from Python's built-in
# Exception class. Custom exceptions let you name errors in a way that makes
# sense for your application.
#
#     class InsufficientFundsError(Exception):
#         """Raised when a withdrawal exceeds the available balance."""
#         pass
#
#     # Usage:
#     raise InsufficientFundsError("Balance too low for this withdrawal.")
#
# ==============================================================================
# PRACTICAL APPLICATION: Customer Account Manager
# ==============================================================================
# A small program that looks up customer accounts, processes withdrawals, and
# demonstrates all exception concepts above.


# ---------------------------------------------------------------------------
# Custom exception
# ---------------------------------------------------------------------------
class InsufficientFundsError(Exception):
    """
    Custom exception raised when a withdrawal amount exceeds the account balance.

    Inheriting from Exception makes this a proper exception that can be caught
    with except, just like ValueError or ZeroDivisionError.
    """
    pass


# ---------------------------------------------------------------------------
# Sample data: customer accounts (dictionary)
# ---------------------------------------------------------------------------
# Key: customer name (string) -> Value: account balance (float)
CUSTOMER_ACCOUNTS = {
    "Alice": 1000.0,
    "Bob": 250.0,
    "Charlie": 50.0,
}


# ---------------------------------------------------------------------------
# Function: look up a customer's balance (demonstrates KeyError)
# ---------------------------------------------------------------------------
def get_balance(customer_name):
    """
    Return the balance for a customer.

    Raises KeyError if the customer is not in our records.
    """
    return CUSTOMER_ACCOUNTS[customer_name]   # Raises KeyError if missing


# ---------------------------------------------------------------------------
# Function: withdraw money (demonstrates raise, ValueError, custom exception)
# ---------------------------------------------------------------------------
def withdraw(balance, amount):
    """
    Withdraw `amount` from `balance` and return the new balance.

    Uses `raise` to validate input:
    - Negative amount -> ValueError
    - Amount greater than balance -> InsufficientFundsError (custom)
    """
    if amount < 0:
        raise ValueError("Withdrawal amount cannot be negative.")
    if amount > balance:
        raise InsufficientFundsError(
            f"Insufficient funds. Balance: {balance}, requested: {amount}."
        )
    return balance - amount


# ---------------------------------------------------------------------------
# Function: safe interest calculation (demonstrates ZeroDivisionError + try/except)
# ---------------------------------------------------------------------------
def calculate_interest_rate(interest, principal):
    """
    Calculate interest rate = interest / principal.

    Handles ZeroDivisionError when principal is 0.
    """
    try:
        rate = interest / principal
    except ZeroDivisionError:
        return "Error: principal cannot be zero."
    else:
        return rate


# ---------------------------------------------------------------------------
# Function: safe list access (demonstrates IndexError)
# ---------------------------------------------------------------------------
def get_account_by_index(accounts_list, index):
    """
    Return the account name at `index` in a list of customer names.

    Handles IndexError when the index is out of range.
    """
    try:
        return accounts_list[index]
    except IndexError:
        return f"Error: account index {index} is out of range."


# ---------------------------------------------------------------------------
# Function: safe file read (demonstrates FileNotFoundError + finally)
# ---------------------------------------------------------------------------
def read_customer_file(filename):
    """
    Read and return the contents of a customer file.

    Handles FileNotFoundError. Uses finally to report completion.
    """
    file_handle = None
    try:
        file_handle = open(filename, "r")
        content = file_handle.read()
    except FileNotFoundError:
        return f"Error: file '{filename}' not found."
    else:
        return content
    finally:
        # Always runs — useful for cleanup or logging.
        if file_handle is not None:
            file_handle.close()
        print(f"[finally] Finished processing file: {filename}")


# ---------------------------------------------------------------------------
# Function: process withdrawal with full exception handling
# ---------------------------------------------------------------------------
def process_withdrawal(customer_name, amount_str):
    """
    Full workflow: look up customer, parse amount, withdraw, return new balance.

    Demonstrates multiple exception types, else, and finally together.
    """
    # 1. Look up customer (may raise KeyError)
    try:
        balance = get_balance(customer_name)
    except KeyError:
        return f"Error: customer '{customer_name}' not found."

    # 2. Convert amount string to number (may raise ValueError)
    try:
        amount = float(amount_str)
    except (ValueError, TypeError):
        return f"Error: '{amount_str}' is not a valid amount."

    # 3. Withdraw (may raise ValueError or InsufficientFundsError)
    try:
        new_balance = withdraw(balance, amount)
    except ValueError as e:
        return f"Error: {e}"
    except InsufficientFundsError as e:
        return f"Error: {e}"
    else:
        return f"Success! {customer_name}'s new balance: {new_balance}"
    finally:
        print(f"[finally] Withdrawal attempt for {customer_name} completed.")


# ---------------------------------------------------------------------------
# Helper: safe conversion (demonstrates catching multiple exception types)
# ---------------------------------------------------------------------------
def safe_convert(value):
    """
    Convert a value to float. Catches both ValueError and TypeError in one block.
    """
    try:
        return float(value)
    except (ValueError, TypeError):
        return "Error: value cannot be converted to a number."


# ---------------------------------------------------------------------------
# Function: run all demos (expected outputs shown in comments)
# ---------------------------------------------------------------------------
def run_demos():
    """Run demonstration scenarios and print expected vs actual results."""
    print("=" * 60)
    print("Day 25 - Python: Exception Handling (Comprehensive)")
    print("=" * 60)
    print()

    # --- Demo 1: KeyError (missing customer) ---
    print("--- Demo 1: Missing customer (KeyError) ---")
    print(f"get_balance('Alice')      -> {get_balance('Alice')}   (expected: 1000.0)")
    print("get_balance('Unknown')    -> ", end="")
    try:
        print(get_balance("Unknown"))
    except KeyError:
        print("KeyError: 'Unknown'  (caught: customer not found)")
    print()

    # --- Demo 2: raise ValueError (negative withdrawal) ---
    print("--- Demo 2: Negative withdrawal amount (raise ValueError) ---")
    print(f"withdraw(100, 50)   -> {withdraw(100, 50)}   (expected: 50.0)")
    print("withdraw(100, -5)   -> ", end="")
    try:
        print(withdraw(100, -5))
    except ValueError as e:
        print(f"ValueError: {e}")
    print()

    # --- Demo 3: raise custom InsufficientFundsError ---
    print("--- Demo 3: Insufficient funds (custom exception) ---")
    print("withdraw(50, 100)   -> ", end="")
    try:
        print(withdraw(50, 100))
    except InsufficientFundsError as e:
        print(f"InsufficientFundsError: {e}")
    print()

    # --- Demo 4: ZeroDivisionError ---
    print("--- Demo 4: Division by zero (ZeroDivisionError) ---")
    print(f"calculate_interest_rate(50, 1000) -> {calculate_interest_rate(50, 1000)}   (expected: 0.05)")
    print(f"calculate_interest_rate(50, 0)    -> {calculate_interest_rate(50, 0)}   (expected: error message)")
    print()

    # --- Demo 5: IndexError ---
    print("--- Demo 5: Invalid list index (IndexError) ---")
    customers = ["Alice", "Bob", "Charlie"]
    print(f"get_account_by_index(customers, 0) -> {get_account_by_index(customers, 0)}   (expected: Alice)")
    print(f"get_account_by_index(customers, 5) -> {get_account_by_index(customers, 5)}   (expected: error message)")
    print()

    # --- Demo 6: FileNotFoundError + finally ---
    print("--- Demo 6: Missing file (FileNotFoundError) + finally ---")
    result = read_customer_file("customers.txt")
    print(result)
    print("(Above: the [finally] line printed before this output.)")
    print()

    # --- Demo 7: Full process_withdrawal workflow ---
    print("--- Demo 7: Full withdrawal workflow ---")
    print(process_withdrawal("Alice", "100"))   # Success: 900.0
    print()
    print(process_withdrawal("Alice", "5000"))  # Insufficient funds
    print()
    print(process_withdrawal("Unknown", "100")) # Customer not found
    print()
    print(process_withdrawal("Bob", "abc"))     # Invalid amount
    print()

    # --- Demo 8: Multiple exception types in one except ---
    print("--- Demo 8: Catching multiple exception types together ---")
    print(f"safe_convert('42')   -> {safe_convert('42')}   (expected: 42.0)")
    print(f"safe_convert('xyz')  -> {safe_convert('xyz')}   (expected: error message)")
    print(f"safe_convert(None)   -> {safe_convert(None)}   (expected: error message, TypeError caught)")
    print()

    print("=" * 60)
    print("All demos complete. See comments for expected outputs.")
    print("=" * 60)


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    run_demos()