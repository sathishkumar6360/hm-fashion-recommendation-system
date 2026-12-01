
import pandas as pd
import random
from pathlib import Path

random.seed(42)

data_folder = Path("data")
data_folder.mkdir(exist_ok=True)

# Create sample articles
articles = pd.DataFrame([
    {
        "article_id": str(100000 + i),
        "prod_name": f"Fashion Item {i}",
        "product_type_name": random.choice(
            ["T-shirt", "Jeans", "Dress", "Jacket", "Shirt"]
        ),
        "colour_group_name": random.choice(
            ["Black", "White", "Blue", "Red", "Green"]
        )
    }
    for i in range(1, 101)
])

# Create sample customers
customers = pd.DataFrame([
    {
        "customer_id": f"CUST{i:04d}",
        "age": random.randint(18, 65)
    }
    for i in range(1, 51)
])

# Create sample transactions
transactions = pd.DataFrame([
    {
        "t_dat": f"2026-11-{random.randint(1, 28):02d}",
        "customer_id": random.choice(customers["customer_id"]),
        "article_id": random.choice(articles["article_id"]),
        "price": round(random.uniform(5, 100), 2),
        "sales_channel_id": random.choice([1, 2])
    }
    for _ in range(1000)
])

articles.to_csv(data_folder / "articles.csv", index=False)
customers.to_csv(data_folder / "customers.csv", index=False)
transactions.to_csv(data_folder / "transactions_train.csv", index=False)

print("Sample data created successfully!")
print("Articles:", len(articles))
print("Customers:", len(customers))
print("Transactions:", len(transactions))
