import numpy as np

sales_dict = {
    "Shop A": {"Apple": 10, "Banana": 5,  "Orange": 8},
    "Shop B": {"Apple": 2,  "Banana": 12, "Orange": 0},
    "Shop C": {"Apple": 7,  "Banana": 3,  "Orange": 15},
}
shops = list(sales_dict.keys())
fruits = list(sales_dict["Shop A"].keys())

shop_to_id = {name:i for i, name in enumerate(shops)}
fruit_to_id = {name:i for i, name in enumerate(fruits)}

sales_matrix = np.zeros((len(shops),len(fruits)))
for s_name, f_data in sales_dict.items():
    for f_name, value in f_data.items():
        s_id = shop_to_id[s_name]
        f_id = fruit_to_id[f_name]
        sales_matrix[s_id,f_id] = value

print(sales_matrix)