"""
Create `week1/product_utils.py` with functions: `filter_in_stock(products)`,
`find_by_category(products, category)`, `average_price(products)`, and `validate_product(product)`.
Python Backend Development
8. Make each function return a value instead of printing inside the function.
9. Have `validate_product` reject a missing name, a negative price, or a non-boolean `in_stock` value.
10. Create `week1/products.json` and load it with `json.load`; call your functions using the loaded data.
11. Handle a missing file and malformed JSON without crashing; print a useful error message.
12. Add at least 3 invalid product examples and confirm validation catches them.
Deliverable: Reusable functions plus a JSON data file and clear exception handling.
"""
import json

def filter_in_stock(products):
    in_stock_list = []
    for product in products:
        if product["in_stock"]:
            in_stock_list.append(product['name'])
    return f"The following items are in-stock: {in_stock_list}"

def find_by_category(products, category):
    category_products = []
    for product in products:
        if product['category'] == category:
            category_products.append(product['name'])
    return f"The following products belong to the {category} category: {category_products}."

def average_price(products):
    total_price = 0
    for product in products:
        total_price += product['price']
    return f"The average price is: ${round(total_price / len(products),2)}"

#reject a missing name, a negative price or non-boolean value
def validate_product(products):
    errors = []
    for product in products:
        if not product["name"]:
            errors.append("Invalid product: Missing Name")

        if product["price"] < 0:
            errors.append(f"{product['name']} can not have a negative price.")

        if not isinstance(product["in_stock"], bool):
            errors.append(f"{product['name']}: in-stock value must be 'true' or 'false'")
    if errors:
        return errors
    return "All products are valid."

try:
    with open("products.json","r") as file:
        products = json.load(file)

except FileNotFoundError as e:
    print(f"Oops! Looks like the file is missing! Error: {e}")

except json.JSONDecodeError as e:
    print(f"Oops! Looks like the file is corrupted! Error: {e}")
else:
    print(validate_product(products))
    print(filter_in_stock(products))
    print(find_by_category(products, "Meat"))
    print(average_price(products))