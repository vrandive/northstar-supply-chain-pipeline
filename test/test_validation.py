import unittest
import pipeline.validation as validation

class TestValidation(unittest.TestCase):
    def test_valid_orders(self):
        order_data=[]
        order = {
            'order_id': '1001',
            'customer': 'Walmart',
            'quantity': '500'
        }
        order_data.append(order)
        test_order_valid, test_order_invalid = validation.validate_orders(order_data)
        assert test_order_valid[0]['reason'] == "-"
        assert len(test_order_valid) == 1
        assert len(test_order_invalid) == 0

    def test_invalid_orders(self):
        order_data=[]
        order = {
            'order_id': '1002',
            'customer': 'Target',
            'quantity': '-500'
        }
        order_data.append(order)
        test_order_valid, test_order_invalid = validation.validate_orders(order_data)
        assert test_order_invalid[0]['reason'] == "Quantity must be greater than 0"
        assert len(test_order_invalid) == 1
        assert len(test_order_valid) == 0

    def test_duplicate_orders(self):
        order_data=[]
        order = {
            'order_id': '1003',
            'customer': 'Walmart',
            'quantity': '500'
        }
        order_2 = {
            'order_id': '1003',
            'customer': 'Target',
            'quantity': '500'
        }
        order_data.append(order)
        order_data.append(order_2)
        test_order_valid, test_order_invalid = validation.validate_orders(order_data)
        assert test_order_invalid[0]['reason'] == "Order ID already used"
        assert len(test_order_invalid) == 1
        assert len(test_order_valid) == 1

    def test_missing_customer(self):
        order_data=[]
        order = {
            'order_id': '1003',
            'customer': '',
            'quantity': '500'
        }
        order_data.append(order)
        test_order_valid, test_order_invalid = validation.validate_orders(order_data)
        assert test_order_invalid[0]['reason'] == "Customer cannot be blank"
        assert len(test_order_invalid) == 1
        assert len(test_order_valid) == 0

    def test_non_int_qty(self):
        order_data=[]
        order = {
            'order_id': '1003',
            'customer': 'Walmart',
            'quantity': 'abc'
        }
        order_data.append(order)
        test_order_valid, test_order_invalid = validation.validate_orders(order_data)
        assert test_order_invalid[0]['reason'] == "Quantity must be an integer"
        assert len(test_order_invalid) == 1
        assert len(test_order_valid) == 0

    def test_zero_qty(self):
        order_data=[]
        order = {
            'order_id': '1003',
            'customer': 'Walmart',
            'quantity': '0'
        }
        order_data.append(order)
        test_order_valid, test_order_invalid = validation.validate_orders(order_data)
        assert test_order_invalid[0]['reason'] == "Quantity must be greater than 0"
        assert len(test_order_invalid) == 1
        assert len(test_order_valid) == 0

    def test_empty_orders(self):
        order_data = []
        test_order_valid, test_order_invalid = validation.validate_orders(order_data)
        assert len(test_order_invalid) == 0
        assert len(test_order_valid) == 0

    def test_empty_order_id(self):
        order_data = []
        order = {
            'order_id': '',
            'customer': 'Walmart',
            'quantity': '500'
        }
        order_data.append(order)
        test_order_valid, test_order_invalid = validation.validate_orders(order_data)
        assert test_order_invalid[0]['reason'] == "Order ID cannot be blank"
        assert len(test_order_invalid) == 1
        assert len(test_order_valid) == 0

    def test_whitespace_order_id(self):
        order_data = []
        order = {
            'order_id': '  ',
            'customer': 'Walmart',
            'quantity': '500'
        }
        order_data.append(order)
        test_order_valid, test_order_invalid = validation.validate_orders(order_data)
        assert test_order_invalid[0]['reason'] == "Order ID cannot be blank"
        assert len(test_order_invalid) == 1
        assert len(test_order_valid) == 0

    def test_whitespace_customer(self):
        order_data = []
        order = {
            'order_id': '1004',
            'customer': '  ',
            'quantity': '500'
        }
        order_data.append(order)
        test_order_valid, test_order_invalid = validation.validate_orders(order_data)
        assert test_order_invalid[0]['reason'] == "Customer cannot be blank"
        assert len(test_order_invalid) == 1
        assert len(test_order_valid) == 0

    def test_multiple_validation_errors(self):
        order_data = []
        order = {
            'order_id': '',
            'customer': '  ',
            'quantity': '-500'
        }
        order_data.append(order)
        test_order_valid, test_order_invalid = validation.validate_orders(order_data)
        assert test_order_invalid[0]['reason'] == "Quantity must be greater than 0, Customer cannot be blank, Order ID cannot be blank"
        assert len(test_order_invalid) == 1
        assert len(test_order_valid) == 0