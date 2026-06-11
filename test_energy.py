import unittest
from Miniproject import calculate_energy_financials

class TestEnergy(unittest.TestCase):
    def test_calculate_energy_financials(self):
        dev_under = [{'old_index': 0, 'new_index': 20000}]
        self.assertEqual(calculate_energy_financials(dev_under), (20000, 0, 60000000))
        dev_over = [{'old_index': 0, 'new_index': 60000}]
        self.assertEqual(calculate_energy_financials(dev_over), (60000, 3, 174600000))
        dev_exact = [{'old_index': 0, 'new_index': 50000}]
        self.assertEqual(calculate_energy_financials(dev_exact), (50000, 3, 145500000))
if __name__ == '__main__':
    unittest.main()