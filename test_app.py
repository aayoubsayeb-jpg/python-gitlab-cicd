
import pytest

from app import add, multiply, subtract, divide


def test_add():
    assert add(5, 3) == 8


def test_multiply():
    assert multiply(5, 3) == 15


def test_subtract():
    assert subtract(5, 3) == 2


def test_divide():
    assert divide(10, 2) == 5


def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(10, 0)
