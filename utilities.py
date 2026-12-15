import random
from datetime import date, timedelta

FIRST_NAMES = {
    "Male": [
        "Waseem", "Sameer", "Aiman",
        "Adnaan", "Adil", "Hamza"
    ],
    "Female": [
        "Zoha", "Hafsa", "Summaiya",
        "Iqra", "Aliza", "Amina"
    ]
}

LAST_NAMES = {
    "Male": [
        "Uddin", "Hussain", "Ali",
        "Qureshi", "Khan",
    ],
    "Female": [
        "Tabassum", "Saleha", "Fatima",
        "Begum", "Sultana",
    ]
}

LOCATIONS = {
    "Hyderabad": "Telangana",
    "Mumbai": "Maharashtra",
    "Bengaluru": "Karnataka",
    "Chennai": "Tamil Nadu",
    "Pune": "Maharashtra",
    "Kolkata": "West Bengal",
    "Ahmedabad": "Gujarat",
    "Jaipur": "Rajasthan"
}

PRODUCTS = [
    ("P001", "Electronics", "Smartphone", 18000, 13500),
    ("P002", "Electronics", "Headphones", 2500, 1400),
    ("P003", "Fashion", "T-Shirt", 799, 350),
    ("P004", "Fashion", "Jeans", 1799, 950),
    ("P005", "Groceries", "Rice 5kg", 450, 330),
    ("P006", "Groceries", "Cooking Oil 1L", 180, 125),
    ("P007", "Home & Kitchen", "Mixer Grinder", 3500, 2300),
    ("P008", "Home & Kitchen", "Water Bottle", 599, 260),
    ("P009", "Sports", "Football", 999, 500),
    ("P010", "Sports", "Dumbbells", 1499, 850)
]

def generate_customer(customer_id):

    gender = random.choice(["Male", "Female"])

    name = (
        random.choice(FIRST_NAMES[gender])
        + " "
        + random.choice(LAST_NAMES[gender])
    )

    city = random.choice(list(LOCATIONS))

    return {
        "Customer_ID": f"CUST{customer_id:04d}",
        "Customer_Name": name,
        "Age": random.randint(18, 70),
        "Gender": gender,
        "City": city,
        "State": LOCATIONS[city]

    }
def generate_order_date():

    start = date(2026, 1, 1)
    end = date(2026, 11, 30)

    return start + timedelta(
        days=random.randint(0, (end - start).days)
    )
def generate_product():

    return random.choice(PRODUCTS)
def generate_discount():

    return random.choices(
        [0, 5, 10, 15, 20],
        weights=[35, 15, 30, 15, 5],
        k=1
    )[0]
def generate_order_status():

    return random.choices(
        ["Completed", "Returned", "Cancelled"],
        weights=[88, 7, 5],
        k=1
    )[0]
def calculate_financials(
    quantity, price, cost, discount, status
):

    gross_sales = round(quantity * price, 2)

    discount_amount = round(
        gross_sales * discount / 100, 2
    )

    revenue = round(
        gross_sales - discount_amount, 2
    )

    profit = round(
        revenue - quantity * cost, 2
    )

    if status != "Completed":
        revenue = 0.0
        profit = 0.0

    return gross_sales, discount_amount, revenue, profit
