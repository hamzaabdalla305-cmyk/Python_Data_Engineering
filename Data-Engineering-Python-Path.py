raw_sales = [
    {"item": " laptop", "price": " 1000 ", "quantity": 1},
    {"item": "MOUSE ", "price": "25", "quantity": 4},
    {"item": " Monitor", "price": " 200", "quantity": 2}
]
clean_sales = []
for salse in raw_sales:
    
    clean_sale = {}
    for key, value in salse.items():
        clean_key = key.strip().lower()
        clean_value = value
        if clean_key == "price" or clean_key == "quantity":
            clean_value = float(clean_value)
        clean_sale[clean_key] = clean_value
    total=clean_sale["price"] * clean_sale["quantity"] * 1.15
    if total > 1000:
        clean_sale["status"] = "Premium"
    else:
        clean_sale["status"] = "Standard" 
        clean_sales.append(clean_sale)
    print(clean_sale)
     
    


