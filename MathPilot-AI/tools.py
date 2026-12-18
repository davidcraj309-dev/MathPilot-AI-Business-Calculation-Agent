
import math
from langchain_core.tools import tool


# 1. Basic Calculator
@tool
def calculator(a: float, b: float, operation: str):
    """Perform addition, subtraction, multiplication or division."""

    if operation == "add":
        return a + b

    elif operation == "subtract":
        return a - b

    elif operation == "multiply":
        return a * b

    elif operation == "divide":
        if b == 0:
            return "Cannot divide by zero"

        return a / b

    else:
        return "Invalid operation"


# 2. GST Calculator
@tool
def gst(amount: float, rate: float):
    """Calculate GST and total amount."""

    if amount < 0 or rate < 0:
        return "Invalid amount or GST rate"

    tax = amount * rate / 100
    total = amount + tax

    return {
        "gst": round(tax, 2),
        "total": round(total, 2)
    }


# 3. Discount Calculator
@tool
def discount(amount: float, rate: float):
    """Calculate discount and final price."""

    if amount < 0 or rate < 0 or rate > 100:
        return "Invalid amount or discount rate"

    saving = amount * rate / 100
    total = amount - saving

    return {
        "discount": round(saving, 2),
        "total": round(total, 2)
    }


# 4. Profit Margin Calculator
@tool
def profit_margin(cost: float, revenue: float):
    """Calculate profit and profit margin percentage."""

    if revenue <= 0 or cost < 0:
        return "Invalid cost or revenue"

    profit = revenue - cost
    margin = (profit / revenue) * 100

    return {
        "profit": round(profit, 2),
        "margin_percent": round(margin, 2)
    }


# 5. EMI Calculator
@tool
def emi(principal: float, annual_rate: float, months: int):
    """Calculate estimated monthly loan EMI."""

    if principal <= 0 or annual_rate < 0 or months <= 0:
        return "Invalid loan details"

    rate = annual_rate / 12 / 100

    if rate == 0:
        payment = principal / months

    else:
        power = (1 + rate) ** months
        payment = (principal * rate * power) / (power - 1)

    interest = (payment * months) - principal

    return {
        "monthly_payment": round(payment, 2),
        "total_interest": round(interest, 2)
    }


# 6. ROI Calculator
@tool
def roi(cost: float, final_value: float):
    """Calculate simple return on investment percentage."""

    if cost <= 0:
        return "Investment must be greater than zero"

    profit = final_value - cost
    result = (profit / cost) * 100

    return {
        "roi_percent": round(result, 2)
    }


# 7. Invoice Calculator
@tool
def invoice(quantity: int, unit_price: float, gst_rate: float):
    """Calculate invoice amount including GST."""

    if quantity <= 0 or unit_price < 0 or gst_rate < 0:
        return "Invalid invoice details"

    subtotal = quantity * unit_price
    tax = subtotal * gst_rate / 100
    total = subtotal + tax

    return {
        "subtotal": round(subtotal, 2),
        "gst": round(tax, 2),
        "total": round(total, 2)
    }


# 8. Break-even Calculator
@tool
def break_even(fixed_cost: float, selling_price: float, variable_cost: float):
    """Calculate the number of units required to break even."""

    if fixed_cost < 0 or variable_cost < 0:
        return "Invalid cost"

    if selling_price <= variable_cost:
        return "Selling price must be greater than variable cost"

    profit_per_unit = selling_price - variable_cost
    units = fixed_cost / profit_per_unit

    return {
        "units": math.ceil(units)
    }


# Register all tools
business_tools = [
    calculator,
    gst,
    discount,
    profit_margin,
    emi,
    roi,
    invoice,
    break_even
]
