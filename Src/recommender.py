
import pandas as pd
from pathlib import Path


class FashionRecommender:

    def __init__(self):
        project_root = Path(__file__).resolve().parents[1]

        self.articles_path = project_root / "data" / "articles.csv"
        self.transactions_path = project_root / "data" / "transactions_train.csv"

        self.articles = None
        self.transactions = None
        self.popular_articles = None

    def load_data(self):
        self.articles = pd.read_csv(
            self.articles_path,
            dtype={"article_id": str}
        )

        self.transactions = pd.read_csv(
            self.transactions_path,
            dtype={"article_id": str, "customer_id": str}
        )

        print("Data loaded successfully!")
        return self.articles, self.transactions

    def train(self):
        if self.transactions is None:
            raise ValueError("Load data before training.")

        self.popular_articles = (
            self.transactions.groupby("article_id")
            .size()
            .sort_values(ascending=False)
            .reset_index(name="purchase_count")
        )

        print("Recommendation engine trained!")
        return self.popular_articles

    def recommend(self, customer_id, top_n=5):
        if self.popular_articles is None:
            raise ValueError("Train the engine first.")

        purchased = set(
            self.transactions.loc[
                self.transactions["customer_id"] == customer_id,
                "article_id"
            ]
        )

        recommendations = self.popular_articles[
            ~self.popular_articles["article_id"].isin(purchased)
        ].head(top_n)

        return recommendations.merge(
            self.articles,
            on="article_id",
            how="left"
        )
