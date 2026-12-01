"""
Tests for Day 25 - Exception Handling in
01-python-fundamentals/day25-exception-handling.py.

Covers:
    - Successful execution without exceptions.
    - Handling invalid input (ValueError).
    - Handling division by zero (ZeroDivisionError).
    - Handling missing dictionary keys (KeyError).
    - Custom exception behaviour (InsufficientFundsError).
    - Finally block execution.
    - Multiple exception types in one except block.
    - FileNotFoundError handling.

The implementation is loaded by file path so the tests work regardless of
the current working directory.
"""

import importlib.util
import os

# Load day25-exception-handling.py by file path.
_module_path = os.path.join(os.path.dirname(__file__), "day25-exception-handling.py")
_spec = importlib.util.spec_from_file_location(
    "day25_exception_handling", _module_path)
_module = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_module)

get_balance = _module.get_balance
withdraw = _module.withdraw
calculate_interest_rate = _module.calculate_interest_rate
get_account_by_index = _module.get_account_by_index
read_customer_file = _module.read_customer_file
process_withdrawal = _module.process_withdrawal
safe_convert = _module.safe_convert
InsufficientFundsError = _module.InsufficientFundsError
CUSTOMER_ACCOUNTS = _module.CUSTOMER_ACCOUNTS


# -----------------------------------------------------------
# Successful execution without exceptions
# -----------------------------------------------------------

def test_get_balance_successful_execution():
    """Looking up an existing customer returns the balance without error."""
    assert get_balance("Alice") == 1000.0
    assert get_balance("Bob") == 250.0
    assert get_balance("Charlie") == 50.0


def test_withdraw_successful_execution():
    """A valid withdrawal returns the new balance without error."""
    assert withdraw(100.0, 50.0) == 50.0
    assert withdraw(250.0, 250.0) == 0.0


def test_calculate_interest_rate_successful():
    """Normal interest calculation works without error."""
    assert calculate_interest_rate(50, 1000) == 0.05


# -----------------------------------------------------------
# Handling invalid input (ValueError)
# -----------------------------------------------------------

def test_withdraw_negative_amount_raises_value_error():
    """A negative withdrawal amount raises ValueError."""
    try:
        withdraw(100.0, -10.0)
        assert False, "Expected ValueError was not raised."
    except ValueError:
        pass  # Expected behaviour


def test_process_withdrawal_invalid_amount():
    """A non-numeric amount string returns an error message."""
    result = process_withdrawal("Alice", "abc")
    assert isinstance(result, str)
    assert "not a valid amount" in result


# -----------------------------------------------------------
# Handling division by zero (ZeroDivisionError)
# -----------------------------------------------------------

def test_calculate_interest_rate_zero_principal():
    """Zero principal returns an error message instead of crashing."""
    result = calculate_interest_rate(50, 0)
    assert isinstance(result, str)
    assert "zero" in result.lower()


# -----------------------------------------------------------
# Handling missing dictionary keys (KeyError)
# -----------------------------------------------------------

def test_get_balance_missing_customer_raises_key_error():
    """Looking up a missing customer raises KeyError."""
    try:
        get_balance("UnknownCustomer")
        assert False, "Expected KeyError was not raised."
    except KeyError:
        pass  # Expected behaviour


def test_process_withdrawal_missing_customer():
    """A missing customer returns an error message."""
    result = process_withdrawal("Nobody", "100")
    assert isinstance(result, str)
    assert "not found" in result.lower()


# -----------------------------------------------------------
# Custom exception behaviour
# -----------------------------------------------------------

def test_withdraw_insufficient_funds_raises_custom_exception():
    """Withdrawing more than the balance raises InsufficientFundsError."""
    try:
        withdraw(50.0, 100.0)
        assert False, "Expected InsufficientFundsError was not raised."
    except InsufficientFundsError:
        pass  # Expected behaviour


def test_insufficient_funds_error_is_subclass_of_exception():
    """InsufficientFundsError inherits from Exception."""
    assert issubclass(InsufficientFundsError, Exception)


def test_process_withdrawal_insufficient_funds():
    """Insufficient funds returns an error message."""
    result = process_withdrawal("Alice", "5000")
    assert isinstance(result, str)
    assert "insufficient" in result.lower()


# -----------------------------------------------------------
# Finally block execution
# -----------------------------------------------------------

def test_process_withdrawal_finally_always_runs():
    """The finally block prints a completion message for every withdrawal."""
    import io
    import sys

    # Capture stdout to verify the finally message is printed.
    captured_output = io.StringIO()
    sys.stdout = captured_output

    process_withdrawal("Alice", "50")

    sys.stdout = sys.__stdout__
    output = captured_output.getvalue()
    assert "finally" in output.lower()
    assert "completed" in output.lower()


# -----------------------------------------------------------
# Multiple exception types in one except block
# -----------------------------------------------------------

def test_safe_convert_catches_value_error_and_type_error():
    """safe_convert catches both ValueError and TypeError."""
    assert safe_convert("42") == 42.0
    assert isinstance(safe_convert("xyz"), str)
    assert isinstance(safe_convert(None), str)


# -----------------------------------------------------------
# FileNotFoundError handling
# -----------------------------------------------------------

def test_read_customer_file_missing_file():
    """Reading a missing file returns an error message."""
    result = read_customer_file("nonexistent_file_12345.txt")
    assert isinstance(result, str)
    assert "not found" in result.lower()


if __name__ == "__main__":
    test_get_balance_successful_execution()
    test_withdraw_successful_execution()
    test_calculate_interest_rate_successful()

    test_withdraw_negative_amount_raises_value_error()
    test_process_withdrawal_invalid_amount()

    test_calculate_interest_rate_zero_principal()

    test_get_balance_missing_customer_raises_key_error()
    test_process_withdrawal_missing_customer()

    test_withdraw_insufficient_funds_raises_custom_exception()
    test_insufficient_funds_error_is_subclass_of_exception()
    test_process_withdrawal_insufficient_funds()

    test_process_withdrawal_finally_always_runs()

    test_safe_convert_catches_value_error_and_type_error()

    test_read_customer_file_missing_file()

    print("All test_day25_exception_handling tests passed!")