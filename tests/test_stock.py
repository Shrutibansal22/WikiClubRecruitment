import pytest
from stock.main import process_stock

def test_total_value():
    products = [
        ("p001", 100.0, 2),
        ("p002", 50.0, 1)
    ]
    total, out = process_stock(products)
    assert total == 250.0
    assert out == []

def test_string_price():
    products = [
        ("p001", "100.0", 3)
    ]
    total, out = process_stock(products)
    assert total == 300.0
    assert out == []

def test_negative_stock():
    products = [
        ("p001", 100.0, -2)
    ]
    total, out = process_stock(products)
    assert total == 0.0
    assert "p001" in out

def test_zero_stock():
    products = [
        ("p001", 100.0, 0)
    ]
    total, out = process_stock(products)
    assert total == 0.0
    assert out == ["p001"]

def test_invalid_price():
    products = [
        ("p001", "abc", 5)
    ]
    total, out = process_stock(products)
    assert total == 0.0
    assert "p001" in out
