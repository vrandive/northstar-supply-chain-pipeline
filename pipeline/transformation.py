import pipeline.config as config
import copy

def transform_orders(valid_data):
    transformed_data = []
    for row in valid_data:
        row_copy = copy.deepcopy(row)
        row_copy['order_value'] = int(row_copy['quantity']) * config.UNIT_PRICE
        transformed_data.append(row_copy)
    return transformed_data
