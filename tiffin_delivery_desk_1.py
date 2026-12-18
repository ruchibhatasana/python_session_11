import math

kitchen_x = 0
kitchen_y = 0

x = int(input("Enter customer x coordinate (0-20): "))
y = int(input("Enter customer y coordinate (0-20): "))

distance = math.sqrt((x - kitchen_x) ** 2 + (y - kitchen_y) ** 2)

distance = round(distance, 1)

print("Delivery distance:", distance, "km")

if distance <= 5:
    print("Free delivery")
else:
    print("Delivery charges applicable")