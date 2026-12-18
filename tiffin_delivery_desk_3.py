import math
import random

kitchen_x = 0
kitchen_y = 0

order_id = random.randint(1000, 9999)

print("===== TIFFIN DELIVERY DESK =====")
print("Order ID: TF-" + str(order_id))

x = int(input("Enter customer x coordinate (0-20): "))
y = int(input("Enter customer y coordinate (0-20): "))

distance = math.sqrt((x - kitchen_x) ** 2 + (y - kitchen_y) ** 2)
distance = round(distance, 1)

print("\nDelivery distance:", distance, "km")

if distance <= 5:
    print("Free delivery")
    delivery_charge = 0
else:
    delivery_charge = math.ceil(distance) * 10
    print("Delivery charges applicable")

tiffins = int(input("\nEnter number of tiffins (1-40): "))

bags = math.ceil(tiffins / 4)
free_tiffins = math.floor(tiffins / 5)

lucky_value = random.random()

print("\nLucky draw value:", round(lucky_value, 2))

if lucky_value < 0.2:
    discount = 50
    print("Congratulations! ₹50 discount applied.")
else:
    discount = 0
    print("No discount applied.")

final_delivery_charge = max(0, delivery_charge - discount)

print("\n===== TIFFIN DELIVERY BILL =====")
print("Order ID: TF-" + str(order_id))
print("Total tiffins:", tiffins)
print("Bags needed:", bags)
print("Free tiffins earned:", free_tiffins)
print("Delivery distance:", distance, "km")
print("Delivery charge: ₹", delivery_charge)
print("Discount: ₹", discount)
print("Final delivery charge: ₹", final_delivery_charge)
