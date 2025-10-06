def retrieve_products() -> dict:
    return {
        "product": [
            {"product_name": "apple", "price" : "85"},
            {"product_name": "mango", "price" : "60"},
        ]
    }

products = retrieve_products()
key = "product"

for p in products.get(key, []):
    print(f"{p.get('product_name')} \t\t {p.get('price')}")
