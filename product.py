
import csv

products = [
    {"id": 1, "name": "keyboard", "price": 89, "in_stock": True},
    {"id": 2, "name": "monitor", "price": 499, "in_stock": False},
    {"id": 3, "name": "mouse", "price": 35, "in_stock": True},
]

def uloz_produkty(products):
    with open("products.csv", "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["id", "name", "price", "in_stock"])
        writer.writeheader()
        writer.writerows(products)

def nacti_produkty():
    with open("products.csv", "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        return list(reader)

def preved_typy(products):
    for product in products:
        product["id"] = int(product["id"])
        product["price"] = int(product["price"])
        product["in_stock"] = product["in_stock"] == "True"
    return products

uloz_produkty(products)
loaded = nacti_produkty()
loaded = preved_typy(loaded)

for i in loaded:
    print(i)
