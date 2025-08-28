import joblib
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

def generate_model():
    # Sample product data (Product ID, Name, Category, Brand, Price)
    products = pd.DataFrame({
        'product_id': [1, 2, 3, 4, 5],
        'name': ['Laptop A', 'Laptop B', 'Smartphone X', 'Smartphone Y', 'Tablet Z'],
        'category': ['Laptop', 'Laptop', 'Smartphone', 'Smartphone', 'Tablet'],
        'brand': ['BrandA', 'BrandB', 'BrandX', 'BrandY', 'BrandZ'],
        'price': [1000, 1200, 800, 900, 600]
    })

    # Create a feature matrix
    categories = pd.get_dummies(products['category'], prefix='category')
    brands = pd.get_dummies(products['brand'], prefix='brand')
    product_features = pd.concat([categories, brands, products[['price']]], axis=1)

    # Compute cosine similarity
    cosine_sim = cosine_similarity(product_features, product_features)

    # Save the product data and cosine similarity matrix into .pkl files
    joblib.dump(products, '../models/content_filtering/products.pkl')
    joblib.dump(cosine_sim, '../models/content_filtering/cosine_sim.pkl') 

    print("Model saved successfully as 'products.pkl' and 'cosine_sim.pkl'")

# This block of code will run only if the script is executed directly
if __name__ == "__main__":
    generate_model()
