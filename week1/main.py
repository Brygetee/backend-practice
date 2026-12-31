# 17.Create `week1/main.py` that imports the modules, creates 3 Product objects, and prints their dictionary representations.

import day3_models
import day3_utils
from day3_data_loader import load_products

products = load_products()
for product in products[:3]:
    print(product.product_dictionary())
