# collaborative_filtering.py
import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from collections import Counter

# Function to load and preprocess the data
def load_and_preprocess_data(file_path):
    data = pd.read_csv(file_path)

    # Convert 'GROSS AMT' to numeric and handle missing values
    data['GROSS AMT'] = pd.to_numeric(data['GROSS AMT'], errors='coerce')
    data['GROSS AMT'].fillna(0, inplace=True)

    return data

# Function to create a customer-product pivot table
def create_customer_product_matrix(data):
    customer_product_matrix = data.pivot_table(
        index='CUSTOMER',
        columns='SKU',
        values='GROSS AMT',
        aggfunc='sum',
        fill_value=0
    )
    return customer_product_matrix

# Function to normalize the customer-product matrix
def normalize_matrix(customer_product_matrix):
    normalized_df = customer_product_matrix - customer_product_matrix.mean(axis=1).values.reshape(-1, 1)
    return normalized_df

# Function to calculate cosine similarity between customers
def compute_customer_similarity(normalized_df):
    customer_similarity = cosine_similarity(normalized_df)
    customer_similarity_matrix = pd.DataFrame(customer_similarity, index=normalized_df.index, columns=normalized_df.index)
    return customer_similarity_matrix

# Function to recommend products based on similar customers
def recommend_products(customer_name, customer_product_matrix, customer_similarity_matrix, num_recommendations=5):
    if customer_name not in customer_similarity_matrix.index:
        print(f"Customer '{customer_name}' not found.")
        return []

    # Get the most similar customers to the target customer
    similar_customers = customer_similarity_matrix[customer_name].sort_values(ascending=False).index[1:]  # Exclude the customer themselves
    product_counter = Counter()

    # Collect products purchased by similar customers
    for customer in similar_customers:
        purchased_products = customer_product_matrix.loc[customer][customer_product_matrix.loc[customer] > 0].index.tolist()
        product_counter.update(purchased_products)

        # Stop once we have enough products for recommendations
        if len(product_counter) >= num_recommendations * 2:
            break

    # Exclude products already purchased by the target customer
    target_purchased = customer_product_matrix.loc[customer_name][customer_product_matrix.loc[customer_name] > 0].index.tolist()
    for product in target_purchased:
        if product in product_counter:
            del product_counter[product]

    # Return the top 'num_recommendations' products
    recommended = [product for product, count in product_counter.most_common(num_recommendations)]
    return recommended
# Main function to tie everything together
def main(file_path, customer_name, num_recommendations=5):
    data = load_and_preprocess_data(file_path)
    customer_product_matrix = create_customer_product_matrix(data)
    normalized_df = normalize_matrix(customer_product_matrix)
    customer_similarity_matrix = compute_customer_similarity(normalized_df)
    
    customer_product_matrix.to_pickle('../models/collaborative_filtering/customer_product_matrix.pkl')
    customer_similarity_matrix.to_pickle('../models/collaborative_filtering/customer_similarity_matrix.pkl')

    recommended_items = recommend_products(customer_name, customer_product_matrix, customer_similarity_matrix, num_recommendations)
    print(f"Recommended Items for {customer_name}: {recommended_items}")

if __name__ == "__main__":
    file_path = 'https://raw.githubusercontent.com/Dimanjan/csv/master/International%20sale%20Report.csv'  # Update if needed
    # Test 1 customer alse after matrix calculations
    customer_name = 'REVATHY LOGANATHAN'  # Update with desired customer name
    num_recommendations = 5
    main(file_path, customer_name, num_recommendations)
