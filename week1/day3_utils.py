def filter_in_stock(products: list) -> str:
    """Returns list of products in-stock."""
    in_stock_list = []
    for product in products:
        if product["in_stock"]:
            in_stock_list.append(product['name'])
    return f"The following items are in-stock: {in_stock_list}"


def find_by_category(products: list, category: str) -> str:
    """Returns list of products with the same category."""
    category_products = []
    for product in products:
        if product['category'] == category:
            category_products.append(product['name'])
    return f"The following products belong to the {category} category: {category_products}."


def average_price(products: list) -> str:
    """Returns the average price of products."""
    total_price = 0
    for product in products:
        total_price += product['price']
    return f"The average price is: ${round(total_price / len(products), 2)}"


# reject a missing name, a negative price or non-boolean value
def validate_product(products: list) -> list | str:
    """Return a list of errors, or a success message if there are none."""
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
