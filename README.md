
# Fashion Recommendation System

A Python-based fashion recommendation prototype that analyses customer purchase history and recommends popular fashion products through an interactive Streamlit interface.

## Features

- Customer selection through an interactive dashboard
- Purchase-history analysis using Pandas
- Product recommendations based on purchase frequency
- Excludes products already purchased by the selected customer
- Adjustable number of recommendations
- Custom-designed Streamlit UI with colourful product cards
- Synthetic datasets for demonstration and testing

## Tech Stack

- Python
- Pandas
- Streamlit
- HTML and CSS
- Git and GitHub

## Project Structure

```text
hm-fashion-recommendation-system/
│
├── Data/
│   ├── articles.csv
│   ├── customers.csv
│   ├── transactions_train.csv
│   └── app.py
│
├── Src/
│   └── recommender.py
│
├── app.py
├── create-sample_data.py
├── requirements.txt
├── packages.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/sathishkumar6360/hm-fashion-recommendation-system.git
```

### 2. Navigate to the project directory

```bash
cd hm-fashion-recommendation-system
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal to access the application.

## Recommendation Approach

The current prototype uses a purchase-frequency-based recommendation approach:

1. Loads customer transactions and article information.
2. Calculates the purchase frequency of each article.
3. Identifies products already purchased by the selected customer.
4. Recommends popular products that the customer has not purchased.

## Dataset

This project currently uses synthetic sample datasets for demonstration and testing. It does not currently use the official H&M Kaggle dataset.

## Future Improvements

- Integrate the official H&M dataset
- Add product images and detailed product information
- Implement collaborative filtering
- Explore machine learning-based personalized recommendations
- Deploy the application online

## Author

Sathish Kumar

GitHub: https://github.com/sathishkumar6360
