import random

from utilities import (
    generate_order_date,
    generate_product,
    generate_discount,
    generate_order_status,
    calculate_financials
)


def generate_order(order_id, customers):

    customer = random.choice(customers)

    product_id, category, product, price, cost = (
        generate_product()
    )

    if category == "Electronics":
        quantity = random.randint(1, 2)
    else:
        quantity = random.randint(1, 5)

    discount = generate_discount()

    status = generate_order_status()

    channel = random.choice([
        "Online", "Offline"
    ])

    payment = random.choice([
        "UPI",
        "Credit Card",
        "Debit Card",
        "Cash" if channel == "Offline"
        else "Cash on Delivery"
    ])

    gross, discount_amount, revenue, profit = (
        calculate_financials(
            quantity,
            price,
            cost,
            discount,
            status
        )
    )

    return {
        "Order_ID": f"ORD{order_id:05d}",
        **customer,
        "Order_Date": generate_order_date(),
        "Product_ID": product_id,
        "Product_Category": category,
        "Product_Name": product,
        "Quantity": quantity,
        "Unit_Price": price,
        "Unit_Cost": cost,
        "Discount_Percentage": discount,
        "Gross_Sales": gross,
        "Discount_Amount": discount_amount,
        "Revenue": revenue,
        "Profit": profit,
        "Payment_Method": payment,
        "Sales_Channel": channel,
        "Order_Status": status
    }