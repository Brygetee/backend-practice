"""
Hands-on Task — Product Data Practice
1. Create a GitHub repository named `backend-practice` and clone it locally.
2. Create and activate a virtual environment; install no third-party packages yet.
3. Create `week1/day1_products.py` with a list of 8 dictionaries. Each dictionary must contain `name`,
`category`, `price`, and `in_stock`.
4. Print all product names; print products under $50; print only in-stock products; calculate the
number of products in each category.
5. Add one product, update one price, remove one product, and confirm the final list.
6. Use a set to print unique categories and a dictionary to count products per category.
Deliverable: Working script that manipulates product records using lists, dictionaries, sets, loops, and
conditions.
"""
products_list = [
    {"name" : "Lemon", "category" : "Produce", "price" : 0.75, "in_stock" : True},
    {"name" : "Lime", "category" : "Produce", "price" : 0.50,"in_stock" : False},
    {"name" : "Orange", "category" : "Produce", "price" : 1.00, "in_stock" : True},
    {"name" : "Microwave", "category" : "Electronics", "price" : 75.00, "in_stock" : True},
    {"name" : "Milk", "category" : "Dairy", "price" : 5.00, "in_stock" : True},
    {"name" : "Salmon", "category" : "Seafood", "price" : 12.00, "in_stock" : True},
    {"name" : "Chicken", "category" : "Meat", "price" : 8.00, "in_stock" : False},
    {"name" : "Beef", "category" : "Meat", "price" : 8.00,"in_stock" : True}
]
#Print all product names
for product in products_list:
    print(product["name"])

#Print products under $50
for product in products_list:
    if product["price"] < 50:
        print(f'This product is less than $50: {product["name"]}')

#Print only in-stock products
for product in products_list:
    if product["in_stock"]:
        print(f'This product is in stock: {product["name"]}')

#Calculate the number of products in each category.
produce = 0
electronics = 0
dairy = 0
meat = 0
seafood = 0
for product in products_list:
    if product["category"] == "Produce":
        produce += 1
    elif product["category"] == "Electronics":
        electronics += 1
    elif product["category"] == "Meat":
        meat += 1
    elif product["category"] == "Dairy":
        dairy += 1
    elif product["category"] == "Seafood":
        seafood += 1
print(f'There are {produce} item/s in the produce category, {electronics} item/s in the electronics category, {meat} item/s in the meat category, and {seafood} item/s in the seafood category.')

#Add one product, update one price, remove one product, and confirm the final list.
products_list.append({"name" : "Shrimp", "category" : "Seafood", "price" : 6.00,"in_stock" : False})
products_list[0]["price"] = 0.25
del products_list[3]
print(products_list)

#6. Use a set to print unique categories
#create an empty set
unique_categories = set()
#loop through categories
for product in products_list:
    unique_categories.add(product["category"])
print(unique_categories)

# Use a dictionary to count products per category.
# Create an empty dictionary to store each category and its count.
category_counts = {}

# Loop through every product dictionary in products_list.
for product in products_list:

    # Retrieve the current product's category and store it in a variable.
    category = product["category"]

    # Check whether this category already exists as a key in category_counts.
    if category in category_counts:

        # If it exists, increase its current count by 1.
        category_counts[category] += 1

    # If the category does not exist in the dictionary yet:
    else:

        # Create a new key for that category and give it an initial count of 1.
        category_counts[category] = 1

# Print the completed dictionary containing all categories and their counts.
print(category_counts)