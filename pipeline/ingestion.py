import csv
import logging

def load_orders(file_path):
    csv_data = []
    required_columns = ['order_id', 'customer', 'quantity']
    try:
        with open(file_path, newline='', encoding='utf-8-sig') as csvfile:
            reader = csv.DictReader(csvfile)
            if reader.fieldnames:
                missing_columns = set(required_columns) - set(reader.fieldnames)
            else:
                raise ValueError (f"{file_path} is empty")

            if missing_columns:
                raise ValueError (f"{file_path} is missing columns: {missing_columns}")

            for row in reader:
                csv_data.append(row)
            return csv_data

    except FileNotFoundError:
        raise
