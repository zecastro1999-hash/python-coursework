def TopWarehouse(inventory_movements):
    wh_net = {}
    for product, warehouse, qty in inventory_movements:
        if warehouse in wh_net:
            wh_net[warehouse] += qty
        else:
            wh_net[warehouse] = qty

    busiest_warehouse = None
    max_wh_abs = None
    for wh in wh_net:
        net_val = wh_net[wh]
        abs_val = net_val if net_val >= 0 else -net_val
        if max_wh_abs is None or abs_val > max_wh_abs:
            max_wh_abs = abs_val
            busiest_warehouse = wh

    prod_net = {}
    for product, warehouse, qty in inventory_movements:
        if warehouse == busiest_warehouse:
            if product in prod_net:
                prod_net[product] += qty
            else:
                prod_net[product] = qty

    busiest_product = None
    max_prod_abs = None
    for prod in prod_net:
        net_val = prod_net[prod]
        abs_val = net_val if net_val >= 0 else -net_val
        if max_prod_abs is None or abs_val > max_prod_abs:
            max_prod_abs = abs_val
            busiest_product = prod

    return (busiest_warehouse, busiest_product)


inventory_movements = [
    ("Laptop", "West", 50),
    ("Mouse", "East", 100),
    ("Laptop", "Central", -30),
    ("Keyboard", "West", -20),
    ("Mouse", "West", 70),
    ("Monitor", "East", -60),
    ("Keyboard", "Central", 10),
    ("Laptop", "East", -20),
]

print(TopWarehouse(inventory_movements))  # Expected Output: ('West', 'Mouse')
