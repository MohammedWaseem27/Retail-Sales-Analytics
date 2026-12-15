# Retail Sales Analytics – Synthetic Data Generation

## Project Overview

This project generates a realistic, fictional retail sales dataset using Python. It simulates customer purchases across Indian cities, covering customer demographics, product categories, sales transactions, payment methods, discounts, revenue, profit and order status.

The objective is to create a structured dataset for practising data generation, data cleaning, exploratory data analysis (EDA), SQL queries and business intelligence reporting.

## Dataset Features

- 1,000 order records by default, with a configurable number of orders and customers.
- 22 attributes per order.
- Synthetic customer names with configurable male and female name lists.
- Consistent customer IDs, profiles, product prices and city–state mappings.
- Five product categories: Electronics, Fashion, Groceries, Home & Kitchen, and Sports.
- Online and offline sales channels with multiple payment methods.
- Completed, returned and cancelled orders generated using weighted probabilities.
- Automated sales, discount, revenue and gross profit calculations.
- CSV export for further analysis.

## Technologies Used

- **Python** – synthetic data generation and business logic.
- **Pandas** – DataFrame creation, validation and CSV export.
- **Random** – random and weighted data generation.
- **Datetime** – order date generation.
- **Jupyter Notebook** – interactive testing and execution.
- **Visual Studio Code** – development environment.

## Project Structure

```text
Retail_Sales_Analytics/
├── utilities.py          # Customer, product and transaction helper functions
├── order_generator.py    # Generates individual order records
├── generate.ipynb        # Generates, tests and exports the dataset
├── retail_sales.csv      # Generated dataset
├── requirements.txt     # Python dependencies
└── README.md            # Project documentation
```

## Dataset Description

Each row represents an order containing one product type and its quantity. Customers can appear in multiple orders. All monetary values are in Indian rupees (INR).

| Column | Description |
|---|---|
| Order_ID | Unique order identifier |
| Customer_ID | Unique identifier for a customer |
| Customer_Name | Fictional customer name |
| Age | Customer age in years |
| Gender | Generated customer gender |
| City | Customer city |
| State | Corresponding Indian state |
| Order_Date | Date the order was placed |
| Product_ID | Product identifier |
| Product_Category | Product category |
| Product_Name | Product name |
| Quantity | Number of units ordered |
| Unit_Price | Selling price per unit |
| Unit_Cost | Cost per unit |
| Discount_Percentage | Discount applied as a percentage |
| Gross_Sales | Quantity multiplied by unit price |
| Discount_Amount | Monetary value of the discount |
| Revenue | Net sales revenue for completed orders |
| Profit | Gross product profit for completed orders |
| Payment_Method | Selected payment method |
| Sales_Channel | Online or offline |
| Order_Status | Completed, returned or cancelled |

## Financial Calculations

```text
Gross Sales     = Quantity × Unit Price
Discount Amount = Gross Sales × Discount Percentage / 100
Revenue         = Gross Sales − Discount Amount
Gross Profit    = Revenue − (Quantity × Unit Cost)
```

For cancelled and returned orders, revenue and profit are set to zero. Gross sales and discount amounts retain the original order values. Taxes, shipping, overhead and return-processing costs are not included.

## How to Run the Project

1. Download or clone this repository and open the project folder in VS Code.
2. Install the required dependencies in your Python environment:

   ```bash
   pip install -r requirements.txt
   ```

   Alternatively, install the notebook dependencies directly:

   ```bash
   pip install pandas numpy jupyter
   ```

3. Open `generate.ipynb` and select the appropriate Python kernel.
4. Run all notebook cells in order to generate customers, test orders and the full dataset.
5. Convert the records into a Pandas DataFrame and export them to CSV:

   ```python
   df = pd.DataFrame(orders)
   df["Order_Date"] = pd.to_datetime(df["Order_Date"])
   df.to_csv("retail_sales.csv", index=False)
   ```

6. Open `retail_sales.csv` using Excel, Pandas or another analytics tool.

The record counts can be adjusted using `TOTAL_CUSTOMERS` and `TOTAL_ORDERS` in the notebook. A fixed random seed (`random.seed(42)`) supports reproducible results when the same code and cell sequence are used.

## Potential Business Analysis

- Total revenue, gross profit and average completed order value.
- Monthly sales trends and month-on-month growth.
- Best-selling products and highest-performing categories.
- City-wise and state-wise sales performance.
- Online versus offline sales performance.
- Customer purchasing behaviour and repeat customers.
- Payment preferences and return or cancellation rates.
- Impact of discounts on gross profit margins.

## Future Enhancements

- Perform detailed exploratory data analysis using Pandas and NumPy.
- Create visualizations using Matplotlib and Seaborn.
- Import the dataset into Microsoft SQL Server for SQL analysis.
- Build an interactive Power BI dashboard with sales KPIs.
- Implement RFM-based customer segmentation.
- Extend the generator with seasonal sales patterns and inventory information.

## Disclaimer

This dataset is entirely synthetic and is intended for educational, analytical and portfolio purposes. It contains no actual customer or business records. Generated values and distributions are illustrative and do not represent real retail market statistics.

## Author

**Mohammed Waseemuddin**  
B.E. in Artificial Intelligence and Data Science  
Interests: Data Analytics, Python, SQL and Machine Learning
