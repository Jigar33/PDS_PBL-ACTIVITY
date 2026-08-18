# Tracking total orders

total_orders = 0  # Global variable


def place_order(customer_name, product_name):
    # Using the global keyword to modify the variable outside the function
    global total_orders
    total_orders += 1

    # Local variable (only accessible inside this function)
    order_id = f"ORD-{total_orders}"

    print(f"Order Confirmed: {customer_name} ordered {product_name} (ID: {order_id})")


place_order("Jigar", "Laptop")
place_order("Urvi", "Keyboard")

print(f"Total system orders: {total_orders}")