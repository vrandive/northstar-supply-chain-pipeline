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

        if not row['order_id'].strip():
            error.append('Order ID cannot be blank')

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
            valid_dict['quantity'] = row['quantity']
            valid_dict['status'] = "Valid"
            valid_dict['reason'] = "-"
            result_valid.append(valid_dict)

    return result_valid, result_error
