import json
from day3_models import Product
from day3_utils import validate_product


def load_products() -> list:
    """If file is not missing and uncorrupted, opens json file and loads valid products entries into a list of products."""
    try:
        with open("products.json", "r") as file:
            data = json.load(file)
    except FileNotFoundError as e:
        print(f"Oops! Looks like the file is missing! Error: {e}")
        return []
    except json.JSONDecodeError as e:
        print(f"Oops! Looks like the file is corrupted! Error: {e}")
        return []

    products = []
    for item in data:
        if validate_product([item]) == "All products are valid.":
            products.append(Product(item['name'], item["category"], item["price"], item['in_stock']))
    return products
