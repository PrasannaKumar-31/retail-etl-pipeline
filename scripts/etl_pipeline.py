import pandas as pd
from sqlalchemy import create_engine,text
import logging
import os

# Logging configaration
logging.basicConfig(
    filename="/home/nithish/mini_de_project/logs/etl_log.log",
    level=logging.INFO,
    format="%(asctime)s,%(levelname)s,%(message)s"
)

# Dynamic Project Paths

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

RAW_DATA_PATH = os.path.join(
    BASE_DIR,
    "data",
    "raw"
)

# Database connection details
username = "etl_user"
password = "etl_password123"
host = "localhost"
database = "retail_etl_project"

# Create MySQL connection
engine = create_engine(
    f"mysql+pymysql://{username}:{password}@{host}/{database}"
)

logging.info("Database connection successful!")

#Extracting CSV files

customers_df = pd.read_csv(
    os.path.join(
        RAW_DATA_PATH,
        "customers.csv"
    )
)

products_df = pd.read_csv(
    os.path.join(
        RAW_DATA_PATH,
        "products.csv"
    )
)

sales_df = pd.read_csv(
    os.path.join(
        RAW_DATA_PATH,
        "sales.csv"
    )
)

logging.info(f"""All the CSV files are loaded
             """)

logging.info( f"customers extracted: { len(customers_df) } rows" )
logging.info(  f"products extracted: { len(products_df) } rows" )
logging.info(  f"""sales extracted: { len(sales_df) } rows
             """  )

extracted_customers = len(customers_df)
extracted_products = len(products_df)
extracted_sales = len(sales_df)


#Transforming Data

logging.info("Data Transformation Starts")

# 1. Handling missing values
customers_df["customer_name"] =(
    customers_df["customer_name"].fillna("unknown_customer")
)

# 2. Remove invalid product prices
products_df = products_df[
    products_df["price"] > 0
]

#3. Remove duplicates
sales_df = sales_df.drop_duplicates()

#4. Keeping valid customer ID's 
valid_customer_id = customers_df["customer_id"]

sales_df = sales_df[
    sales_df["customer_id"].isin(valid_customer_id)
    ]
#5. Removing negative amounts
sales_df = sales_df[
    sales_df["amount"] > 0  
]

#6. Handling invalid dates
sales_df["order_date"] = pd.to_datetime(
    sales_df["order_date"],errors = "coerce"
)

logging.info(f"""Data cleaning completed!
             """)

logging.info(f"Removed customers rows: {extracted_customers - len(customers_df)}")
logging.info(f"Removed products rows: {extracted_products - len(products_df)}")
logging.info(f"""Removed sales rows: {extracted_sales - len(sales_df)}
             """)

logging.info(f"Final customers rows: {len(customers_df)}")
logging.info(f"Final products rows: {len(products_df)}")
logging.info(f"""Final sales rows: {len(sales_df)}
             """)



# Load datas to MySQL Database

logging.info(f"""Loading data into MySQL
""")

# Clear the old data
with engine.connect() as conn:
    conn.execute( text("SET FOREIGN_KEY_CHECKS = 0") )

    conn.execute(  text("TRUNCATE TABLE sales")  )
    conn.execute(  text("TRUNCATE TABLE products")  )
    conn.execute(  text("TRUNCATE TABLE customers")  )

    conn.execute( text("SET FOREIGN_KEY_CHECKS = 1") )

    conn.commit()

# Insert cleaned data

customers_df.to_sql(
    "customers",
    con=engine,
    if_exists="append",
    index=False
)

products_df.to_sql(
    "products",
    con=engine,
    if_exists="append",
    index=False
)

sales_df.to_sql(
    "sales",
    con=engine,
    if_exists="append",
    index=False
)

logging.info(f"Customers loaded: {len(customers_df)} rows")
logging.info(f"Products loaded: {len(products_df)} rows")
logging.info(f"""Sales loaded: {len(sales_df)} rows
             """)

logging.info(f"""ETL_Pipeline Competed sucessfully
             """)

