import unittest
import pipeline.transformation as transformation


class TestTransformation(unittest.TestCase):

    def test_unit_price(self):
        order_data=[]
        order = {
            'order_id': '1001',
            'customer': 'Walmart',
            'quantity': '500'
        }
        order_data.append(order)
        transformed_data = transformation.transform_orders(order_data)
        assert transformed_data[0]['order_value'] == 6250

    def test_multiple_orders(self):
        order = [
            {
                'order_id': '1001',
                'customer': 'Walmart',
                'quantity': '500'
            },
            {
                'order_id': '1002',
                'customer': 'Target',
                'quantity': '300'
            }
        ]
        transformed_data = transformation.transform_orders(order)
        assert len(transformed_data) == 2
        assert transformed_data[0]['order_value'] == 6250
        assert transformed_data[1]['order_value'] == 3750

    def test_empty_order(self):
        order_data = []
        transformed_data = transformation.transform_orders(order_data)
        assert transformed_data == []

    def test_preserves_order_fields(self):
        order_data = []
        order = {
            'order_id': '1001',
            'customer': 'Walmart',
            'quantity': '500'
        }
        order_data.append(order)
        transformed_data = transformation.transform_orders(order_data)
        assert transformed_data[0]['order_id'] == '1001'
        assert transformed_data[0]['customer'] == 'Walmart'
        assert transformed_data[0]['quantity'] == '500'
        assert order['order_id'] == '1001'
        assert order['customer'] == 'Walmart'
        assert order['quantity'] == '500'
        print(order_data[0].keys())
