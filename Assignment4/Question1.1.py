# Practice Q2: Create a ShoppingCart class
#             Give it three attributes: cart_id, owner_name which starts at 0.
# Add three methods:
# - add_item(price) — adds a positive price to the total.
# - remove_item(price) — subtracts a positive price, but only if it doesn’t make the total negative.
# - check_total() — prints the current total.
# Test your class: Create a cart, add items costing ₹500 and ₹200, then remove an item costing ₹150. The final total should be 550.

# Also try removing 600 after that. The total should stay at 550.
class ShoppingCart:
    def __init__(self, cart_id, owner_name):
        self.cart_id = cart_id
        self.owner_name = owner_name
        self.total = 0

    def add_item(self, price):
        if price > 0:
            self.total += price
        else:
            print("Enter a positive price.")



    def remove_item(self, price):
        if price <= 0:
            print("Enter a positive price.")
        elif price > self.total:
            print("Not enough in the cart total.")
        else:
            self.total -= price

    def check_total(self):
        print("Total:", self.total)


c1 = ShoppingCart("IOO0234", "Sanket")
c1.add_item(500)
c1.add_item(200)
c1.remove_item(150)

c1.check_total()

c1.remove_item(600)
c1.check_total()