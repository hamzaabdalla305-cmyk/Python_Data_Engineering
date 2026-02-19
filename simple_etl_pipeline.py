# Project: Raw Data Cleaning & Structuring Pipeline
# Author: [abduallah hamza]
# Goal: Convert messy string logs into a structured, immutable Tuple of Dictionaries.
raw_data = [
    "ID:500-ITEM:Monitor-PRICE:200",
    "ID:501-ITEM:Mouse-PRICE:25",
    "ID:500-ITEM:Monitor-PRICE:200", 
    "ID:502-ITEM:Keyboard-PRICE:45"
]
unique_data =set(raw_data)
clean_database =[]
for record in unique_data:
    parts=record.split("-")
    shipment={
        "id":parts[0].split(":")[1],
        "item":parts[1].split(":")[1],
        "price":parts[2].split(":")[1]}
    clean_database.append(shipment)
final_data = tuple(clean_database)
print(final_data) 