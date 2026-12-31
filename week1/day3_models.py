"""
13.Create `week1/models.py` with a `Product` class containing `name`, `category`, `price`, and `in_stock`.
14.Add a method `is_on_sale(max_price)` that returns whether the product price is at or below the limit.
15.Add a method that returns a dictionary representation of the product.
16.Move data-loading and product utility functions into separate modules.
17.Create `week1/main.py` that imports the modules, creates 3 Product objects, and prints their dictionary representations.
18.Add type hints to function parameters and return values; add short docstrings to public functions.
Deliverable: Small multi-file Python package with a Product class, type hints, and separated responsibilities.
"""


class Product:
    def __init__(self, name: str, category: str, price: float, in_stock: bool) -> None:
        self.name = name
        self.category = category
        self.price = price
        self.in_stock = in_stock

    def is_on_sale(self, max_price: float) -> bool:
        """Return True if the price is at or below max_price."""
        if self.price <= max_price:
            return True
        return False

    def product_dictionary(self) -> dict:
        """Return a dictionary of this product's attributes."""
        dictionary = {
            "name": self.name,
            "category": self.category,
            "price": self.price,
            "in_stock": self.in_stock
        }
        return dictionary
