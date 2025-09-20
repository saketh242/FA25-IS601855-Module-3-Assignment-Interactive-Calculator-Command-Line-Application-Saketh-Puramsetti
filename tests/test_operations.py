import pytest
from app.operations.operations import Operations

def test_addition():
    """Test addition operation."""
    assert Operations.addition(2, 3) == 5
    assert Operations.addition(-1, 1) == 0
    assert Operations.addition(0, 0) == 0
    assert Operations.addition(2.5, 3.5) == 6.0

def test_subtraction():
    """Test subtraction operation."""
    assert Operations.subtraction(5, 3) == 2
    assert Operations.subtraction(0, 5) == -5
    assert Operations.subtraction(-2, -2) == 0
    assert Operations.subtraction(10.5, 3.2) == 7.3

def test_multiplication():
    """Test multiplication operation."""
    assert Operations.multiplication(2, 3) == 6
    assert Operations.multiplication(-1, 5) == -5
    assert Operations.multiplication(0, 100) == 0
    assert Operations.multiplication(2.5, 4) == 10.0

def test_division():
    """Test division operation."""
    assert Operations.division(6, 3) == 2
    assert Operations.division(-10, 2) == -5
    assert Operations.division(5, 2) == 2.5
    assert Operations.division(7.5, 2.5) == 3.0

def test_division_by_zero():
    """Test division by zero raises ZeroDivisionError."""
    with pytest.raises(ZeroDivisionError, match="Cannot divide by zero."):
        Operations.division(5, 0)

def test_division_by_zero_negative():
    """Test division by zero with negative number."""
    with pytest.raises(ZeroDivisionError, match="Cannot divide by zero."):
        Operations.division(-10, 0)

def test_division_by_zero_float():
    """Test division by zero with float zero."""
    with pytest.raises(ZeroDivisionError, match="Cannot divide by zero."):
        Operations.division(3.14, 0.0)
