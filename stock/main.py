# stock/main.py
from typing import List, Tuple, Union

Product = Tuple[str, Union[float, str], int]

def process_stock(product_list: List[Product]) -> tuple[float, list[str]]:
    """
    Calculate the total value of all products in stock and 
    return a list of product IDs that are out of stock.

    Args:
        product_list (List[Product]): A list of product tuples 
                                      (Product ID, Price, Stock Quantity)

    Returns:
        tuple[float, list[str]]: (Total stock value, List of out-of-stock product IDs)
    """
    total_value: float = 0.0
    out_of_stock_items: list[str] = []

    for pid, price, quantity in product_list:
        # Convert price to float if needed
        try:
            price_f = float(price)
        except ValueError:
            price_f = 0.0  # If price invalid

        # Treat negative stock as 0
        qty = quantity if quantity > 0 else 0

        stock_value = price_f * qty
        total_value += stock_value

        if qty == 0 or stock_value == 0:
            out_of_stock_items.append(pid)

    return total_value, out_of_stock_items


if __name__ == "__main__":
    products: list[Product] = [
        ("p001", 150.00, 5),
        ("p002", 200.00, 0),
        ("p003", 50.50, 10),
        ("p004", "99.99", 3),
        ("p005", 300.00, 0),
        ("p006", 75.00, -1),
    ]

    stock_value, low_stock = process_stock(products)

    print(f"Total value of all stock: {stock_value}")
    print(f"Out of stock products: {low_stock}")
