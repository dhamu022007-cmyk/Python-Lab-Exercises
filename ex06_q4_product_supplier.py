# 4. Build a simple inventory management system with classes for Product and Supplier.
# i. Use an inner class within the Product class to represent product specifications.
# ii. Implement methods to display product information and find the number of
# references for products and suppliers

import sys
import gc

class Supplier:
    def __init__(self, supplier_name):
        self.supplier_name = supplier_name

class Product:
    def __init__(self, product_name, supplier_obj, color, weight):
        self.product_name = product_name
        self.supplier = supplier_obj
        self.spec = self.Specification(color, weight)

    def display_product_info(self):
        print("\n--- Product Information ---")
        print("Product: " + self.product_name)
        print("Supplier: " + self.supplier.supplier_name)
        self.spec.display_spec()
        print("Product Ref Count: " + str(sys.getrefcount(self) - 1))
        print("Supplier Ref Count: " + str(sys.getrefcount(self.supplier) - 1))

    class Specification:
        def __init__(self, colour, weight):
            self.color = colour
            self.weight = weight

        def display_spec(self):
            print("Specs: Color=" + self.color + ", Weight=" + self.weight)

p_name = input("Enter Product Name: ")
s_name = input("Enter Supplier Name: ")
p_col = input("Enter the colour: ")
p_weight = input("Enter the weight of the product: ")

obj_supplier = Supplier(s_name)
obj_product = Product(p_name, obj_supplier, p_col, p_weight)

obj_product.display_product_info()

print("\nDeleting product reference...")
del obj_product
gc.collect()

print("Supplier Ref Count after product deletion: " + str(sys.getrefcount(obj_supplier) - 1))
