import pytest
from app import calculate_sum, divide

def test_sum():
    # 错误4：断言错误，2+3应该等于5，这里写了6
    assert calculate_sum(2, 3) == 6

def test_divide():
    assert divide(10, 2) == 5
    assert divide(0, 5) == 0
