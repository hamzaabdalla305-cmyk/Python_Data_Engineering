num_oprations = int(input ("Inter the number of process to day:"))
raw_data_list=[]
for i in range(num_oprations):
    data= input(f"enter data for operation #{i+1} (id-name-price-category):")
    raw_data_list.append(data)
print("colected raw data :",raw_data_list)
structured_data = []
for item in raw_data_list:
    parts = item.split("-")
    op_id = parts[0].zfill(5)         
    op_name = parts[1].capitalize()    
    op_price = float(parts[2])         
    op_category = parts[3].upper()     
    operation_dict = {
        "id": op_id,
        "name": op_name,
        "price": op_price,
        "category": op_category
    }
    structured_data.append(operation_dict)
print("-" * 30)
print("Structured Data:")
for entry in structured_data:
    print(entry)
total_sales = 0 
for item in raw_data_list:
    op_price = float(parts[2])
    total_sales += op_price  

print(f"Total Sales: {total_sales}")