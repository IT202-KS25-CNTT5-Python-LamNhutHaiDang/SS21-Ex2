import unittest
from highlands_pos import calculate_total, add_to_order, current_order
from highlands_pos import InvalidQuantityError


class TestHighlandsPOS(unittest.TestCase):

    def setUp(self):
        """Reset cart before each test."""
        current_order.clear()

    def test_calculate_total(self):
        """Test total calculation correctness."""
        current_order.append({"code": "P1", "quantity": 2})
        current_order.append({"code": "F1", "quantity": 1})

        result = calculate_total(current_order)

        self.assertEqual(result, 125000)

    def test_invalid_quantity(self):
        """Test negative quantity raises error."""
        with self.assertRaises(InvalidQuantityError):
            add_to_order("P1", -2)


if __name__ == "__main__":
    unittest.main()