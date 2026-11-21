import csv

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
        print(f"File {file_path} does not exist")
        raise

def validate_orders(data):
    result_valid = []
    result_error = []
    seen_order_ids = set()

    for row in data:
        error_dict = {}
        valid_dict = {}
        error = []
        try:
            quant = int(row['quantity'])
            if quant<=0:
                error.append('Quantity must be greater than 0')

        except ValueError:
            error.append('Quantity must be an integer')

        if row['order_id'] in seen_order_ids:
            error.append('Order ID already used')
        else:
            seen_order_ids.add(row['order_id'])

        if not row['customer'].strip():
            error.append('Customer cannot be blank')

        if error:
            error_dict['order_id'] = row['order_id']
            error_dict['customer'] = row['customer']
            error_dict['quantity'] = row['quantity']
            error_dict['status'] = "Invalid"
            error_dict['reason'] = ", ".join(error)
            result_error.append(error_dict)
        else:
            valid_dict['order_id'] = row['order_id']
            valid_dict['customer'] = row['customer']
            valid_dict['quantity'] = quant
            valid_dict['status'] = "Valid"
            valid_dict['reason'] = "-"
            result_valid.append(valid_dict)

    return result_valid, result_error

def report_validation(valid, invalid):
    count = 0
    for row in invalid:
        if "Order ID already used" in row['reason']:
            count = count + 1

    valid_count = len(valid)
    invalid_count = len(invalid)

    total_count = valid_count + invalid_count

    if total_count > 0:
        validation_success_rate = (valid_count / total_count) * 100
    else:
        validation_success_rate = 0

    return count, valid_count, invalid_count, validation_success_rate


def transform_orders(valid_data):
    transformed_data = []
    for row in valid_data:
        row['order_value'] = row['quantity']*12.50
        transformed_data.append(row)
    return transformed_data

def save_orders(file_path, data):
    if data:
        with open(file_path, mode = "w", newline='', encoding='utf-8-sig') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames= data[0].keys())

            writer.writeheader()
            writer.writerows(data)


orders= load_orders('data/raw/orders.csv')
valid, invalid = validate_orders(orders)
transformed_data = transform_orders(valid)
save_orders('data/processed/valid_orders.csv', transformed_data)
save_orders('data/errors/invalid_orders.csv', invalid)
duplicate_count, valid_count, invalid_count, validation_success_rate = report_validation(valid, invalid)

print(f"Duplicate Orders: {duplicate_count}")
print(f"Valid Orders: {valid_count}")
print(f"Invalid Orders: {invalid_count}")
print(f"Validation Success Rate: {validation_success_rate:.2f}%")

