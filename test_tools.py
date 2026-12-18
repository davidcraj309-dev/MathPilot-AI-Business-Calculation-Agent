
import unittest

from tools import calculator, gst, discount
from tools import profit_margin, emi, roi, invoice, break_even


class TestBusinessTools(unittest.TestCase):

    # 1. Calculator
    def test_calculator(self):

        result = calculator.invoke({
            "a": 10,
            "b": 5,
            "operation": "add"
        })

        self.assertEqual(result, 15)


    # 2. Division by Zero
    def test_division_by_zero(self):

        result = calculator.invoke({
            "a": 10,
            "b": 0,
            "operation": "divide"
        })

        self.assertIsInstance(result, str)


    # 3. GST
    def test_gst(self):

        result = gst.invoke({
            "amount": 5000,
            "rate": 18
        })

        self.assertEqual(result["total"], 5900)


    # 4. Discount
    def test_discount(self):

        result = discount.invoke({
            "amount": 5000,
            "rate": 20
        })

        self.assertEqual(result["total"], 4000)


    # 5. Profit Margin
    def test_profit_margin(self):

        result = profit_margin.invoke({
            "cost": 600,
            "revenue": 1000
        })

        self.assertEqual(result["margin_percent"], 40)


    # 6. EMI
    def test_emi(self):

        result = emi.invoke({
            "principal": 12000,
            "annual_rate": 0,
            "months": 12
        })

        self.assertEqual(result["monthly_payment"], 1000)


    # 7. ROI
    def test_roi(self):

        result = roi.invoke({
            "cost": 100,
            "final_value": 120
        })

        self.assertEqual(result["roi_percent"], 20)


    # 8. Invoice
    def test_invoice(self):

        result = invoice.invoke({
            "quantity": 2,
            "unit_price": 100,
            "gst_rate": 18
        })

        self.assertEqual(result["total"], 236)


    # 9. Break-even
    def test_break_even(self):

        result = break_even.invoke({
            "fixed_cost": 1000,
            "selling_price": 50,
            "variable_cost": 20
        })

        self.assertEqual(result["units"], 34)


if __name__ == "__main__":
    unittest.main()
