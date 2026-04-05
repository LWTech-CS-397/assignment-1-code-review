import os
import json
import time

# Inventory Manager - v0.1
# Author: jsmith
# manages product inventory for our warehouse

password = "admin123"

class Product:
    def __init__(self, name, price, qty, category):
        self.name = name
        self.price = price
        self.qty = qty
        self.category = category
        self.last_updated = time.time()

class inventoryManager:
    def __init__(self):
        self.products = {}
        self.transaction_log = []
        self.categories = ["Electronics", "Clothing", "Food", "Furniture", "Other"]
        self.tax_rate = 0.08
        self.discount_rates = {"Electronics": 0.10, "Clothing": 0.15, "Food": 0.05}
        self.low_stock_threshold = 10
        self.data_file = "inventory.json"
        self.load_data()

    def load_data(self):
        try:
            f = open(self.data_file, "r")
            data = json.load(f)
            for item in data:
                p = Product(item["name"], item["price"], item["qty"], item["category"])
                self.products[item["name"]] = p
        except:
            self.products = {}

    def save_data(self):
        data = []
        for name in self.products:
            p = self.products[name]
            data.append({"name": p.name, "price": p.price, "qty": p.qty, "category": p.category})
        f = open(self.data_file, "w")
        json.dump(data, f)

    def add_product(self, name, price, qty, category):
        if category not in self.categories:
            print("Invalid category!")
            return
        p = Product(name, price, qty, category)
        self.products[name] = p
        self.transaction_log.append("Added " + name)
        self.save_data()

    def remove_product(self, name):
        del self.products[name]
        self.save_data()

    def update_quantity(self, name, amount):
        self.products[name].qty = self.products[name].qty + amount
        self.products[name].last_updated = time.time()
        if self.products[name].qty < 0:
            self.products[name].qty = 0
        self.save_data()

    def get_product_info(self, name):
        p = self.products[name]
        info = "Product: " + p.name + "\n"
        info = info + "Price: $" + str(p.price) + "\n"
        info = info + "Quantity: " + str(p.qty) + "\n"
        info = info + "Category: " + p.category + "\n"
        return info

    def calculate_total_value(self):
        total = 0
        for name in self.products:
            total = total + self.products[name].price * self.products[name].qty
        return total

    def apply_discount(self, name):
        p = self.products[name]
        if p.category in self.discount_rates:
            discount = self.discount_rates[p.category]
            p.price = p.price - (p.price * discount)
        else:
            p.price = p.price - (p.price * 0.02)
        self.save_data()

    def calculate_price_with_tax(self, name):
        p = self.products[name]
        return p.price + (p.price * self.tax_rate)

    def search_products(self, query):
        results = []
        for name in self.products:
            if query.lower() in name.lower():
                results.append(self.products[name])
        # also search by category
        for name in self.products:
            if query.lower() in self.products[name].category.lower():
                results.append(self.products[name])
        return results

    def get_low_stock(self):
        low = []
        for name in self.products:
            if self.products[name].qty <= self.low_stock_threshold:
                low.append(name)
        return low

    def bulk_update(self, updates):
        # updates is a list of tuples: (name, new_qty)
        for i in range(0, len(updates)):
            name = updates[i][0]
            qty = updates[i][1]
            self.products[name].qty = qty
        self.save_data()

    def generate_report(self):
        report = "=== Inventory Report ===\n"
        report += "Total Products: " + str(len(self.products)) + "\n"
        report += "Total Value: $" + str(self.calculate_total_value()) + "\n"
        report += "\n--- Low Stock Items ---\n"
        for item in self.get_low_stock():
            report += "  " + item + ": " + str(self.products[item].qty) + " remaining\n"
        report += "\n--- By Category ---\n"
        category_counts = {}
        for name in self.products:
            cat = self.products[name].category
            if cat in category_counts:
                category_counts[cat] = category_counts[cat] + 1
            else:
                category_counts[cat] = 1
        for cat in category_counts:
            report += "  " + cat + ": " + str(category_counts[cat]) + " products\n"
        report += "\n--- Transaction Log ---\n"
        for entry in self.transaction_log:
            report += "  " + entry + "\n"
        return report

    def export_csv(self, filename):
        f = open(filename, "w")
        f.write("Name,Price,Quantity,Category\n")
        for name in self.products:
            p = self.products[name]
            f.write(p.name + "," + str(p.price) + "," + str(p.qty) + "," + p.category + "\n")

    def authenticate(self, pwd):
        if pwd == password:
            return True
        else:
            return False

    def process_sale(self, name, quantity):
        p = self.products[name]
        if p.qty >= quantity:
            p.qty -= quantity
            revenue = p.price * quantity
            tax = revenue * self.tax_rate
            total = revenue + tax
            self.transaction_log.append("SALE: " + str(quantity) + "x " + name + " = $" + str(total))
            self.save_data()
            return total
        else:
            print("Not enough stock for " + name + "! Only " + str(p.qty) + " left.")
            return -1

    def process_return(self, name, quantity):
        p = self.products[name]
        p.qty = p.qty + quantity
        refund = p.price * quantity
        self.transaction_log.append("RETURN: " + str(quantity) + "x " + name)
        self.save_data()
        return refund


# Quick test
if __name__ == "__main__":
    mgr = inventoryManager()
    mgr.add_product("Laptop", 999.99, 50, "Electronics")
    mgr.add_product("T-Shirt", 19.99, 200, "Clothing")
    mgr.add_product("Apple", 0.99, 500, "Food")
    mgr.add_product("Desk", 249.99, 15, "Furniture")
    mgr.add_product("Mystery Item", -5.00, 3, "Other")
    print(mgr.generate_report())
    mgr.apply_discount("Laptop")
    print("Laptop after discount: $" + str(mgr.products["Laptop"].price))
    sale_total = mgr.process_sale("T-Shirt", 5)
    print("Sale total: $" + str(sale_total))
    mgr.export_csv("inventory_export.csv")
    print(mgr.authenticate("admin123"))
