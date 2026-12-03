import csv

def save_orders(file_path, data):
    if data:
        with open(file_path, mode = "w", newline='', encoding='utf-8-sig') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames= data[0].keys())

            writer.writeheader()
            writer.writerows(data)