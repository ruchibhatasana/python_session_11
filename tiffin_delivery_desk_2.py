import math

kitchen_x = 0
kitchen_y = 0

x = int(input("Enter customer x coordinate (0-20): "))
y = int(input("Enter customer y coordinate (0-20): "))

distance = math.sqrt((x - kitchen_x) ** 2 + (y - kitchen_y) ** 2)

distance = round(distance, 1)

print("\nDelivery distance:", distance, "km")

if distance <= 5:
    print("Free delivery")
    delivery_charge = 0
else:
    print("Delivery charges applicable")
    delivery_charge = math.ceil(distance) * 10

tiffins = int(input("\nEnter number of tiffins (1-40): "))

bags = math.ceil(tiffins / 4)

free_tiffins = math.floor(tiffins / 5)

print("\n===== TIFFIN DELIVERY BILL =====")
print("Total tiffins:", tiffins)
print("Bags needed:", bags)
print("Free tiffins earned:", free_tiffins)
print("Delivery charge: Rs.", delivery_charge)