import unittest
from tools import calculator, gst, discount, profit_margin, emi, roi, invoice, break_even


class TestBusinessTools(unittest.TestCase):
    def test_calculator(self):
        self.assertEqual(calculator.invoke({'a': 10, 'b': 5, 'operation': 'add'}), 15)
        self.assertIsInstance(calculator.invoke({'a': 10, 'b': 0, 'operation': 'divide'}), str)

    def test_business_tools(self):
        self.assertEqual(gst.invoke({'amount': 5000, 'rate': 18})['total'], 5900)
        self.assertEqual(discount.invoke({'amount': 5000, 'rate': 20})['total'], 4000)
        self.assertEqual(profit_margin.invoke({'cost': 600, 'revenue': 1000})['margin_percent'], 40)
        self.assertEqual(emi.invoke({'principal': 12000, 'annual_rate': 0, 'months': 12})['monthly_payment'], 1000)
        self.assertEqual(roi.invoke({'cost': 100, 'final_value': 120})['roi_percent'], 20)
        self.assertEqual(invoice.invoke({'quantity': 2, 'unit_price': 100, 'gst_rate': 18})['total'], 236)
        self.assertEqual(break_even.invoke({'fixed_cost': 1000, 'selling_price': 50, 'variable_cost': 20})['units'], 34)


if __name__ == '__main__':
    unittest.main()
