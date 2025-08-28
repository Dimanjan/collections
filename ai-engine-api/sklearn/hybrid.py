import os
import joblib
import numpy as np
import pandas as pd
from sklearn.decomposition import TruncatedSVD
from sklearn.metrics.pairwise import cosine_similarity

# Function to perform Matrix Factorization using SVD
def matrix_factorization_svd(rating_matrix, n_components=5):
    """
    Perform matrix factorization using SVD.

    Parameters:
    rating_matrix (DataFrame): The user-item interaction matrix.
    n_components (int): The number of latent features (components).

    Returns:
    U (ndarray): User latent factors.
    Sigma (ndarray): Singular values.
    Vt (ndarray): Item latent factors.
    """
    # Apply SVD (Truncated SVD for dimensionality reduction)
    svd = TruncatedSVD(n_components=n_components)
    U = svd.fit_transform(rating_matrix)  # User latent features
    Sigma = np.diag(svd.singular_values_)  # Singular values (as diagonal matrix)
    Vt = svd.components_  # Item latent features
    
    return U, Sigma, Vt

# Function to compute cosine similarity for Content-Based Filtering
def content_based_filtering(product_features):
    """
    Compute cosine similarity for content-based filtering.

    Parameters:
    product_features (DataFrame): Product features like category, brand, price, etc.

    Returns:
    cosine_sim (ndarray): Cosine similarity matrix.
    """
    cosine_sim = cosine_similarity(product_features, product_features)
    return cosine_sim

# Function to perform Hybrid Recommendation
def hybrid_recommendation(user_id, rating_matrix, cosine_sim, U, Sigma, Vt, alpha=0.5):
    """
    Combine collaborative and content-based filtering for hybrid recommendations.

    Parameters:
    user_id (int): The user for whom recommendations are being made.
    rating_matrix (DataFrame): The user-item interaction matrix.
    cosine_sim (ndarray): Cosine similarity matrix (content-based).
    U (ndarray): User latent factors (from SVD).
    Sigma (ndarray): Singular values (from SVD).
    Vt (ndarray): Item latent factors (from SVD).
    alpha (float): Weight for combining collaborative and content-based results.

    Returns:
    recommended_items (list): List of recommended item indices.
    """
    # Collaborative Filtering (SVD-based prediction)
    user_ratings = rating_matrix.iloc[user_id].values  # User ratings
    predicted_ratings = np.dot(U[user_id, :], np.dot(Sigma, Vt))  # Predicted ratings
    collaborative_scores = predicted_ratings  # SVD-based predicted ratings

    # Content-Based Filtering (Cosine similarity-based prediction)
    similar_items = cosine_sim[user_id]  # Get similar items based on content

    # Hybrid Recommendation: Weighted combination of both methods
    hybrid_scores = alpha * collaborative_scores + (1 - alpha) * similar_items

    # Recommend top N items (excluding items already rated by the user)
    recommended_items = hybrid_scores.argsort()[-10:][::-1]
    return recommended_items

# Function to save the models to disk
def save_models(U, Sigma, Vt, cosine_sim, output_dir):
    """
    Save the models (U, Sigma, Vt, cosine_sim) to disk in the specified directory.

    Parameters:
    U (ndarray): User latent factors.
    Sigma (ndarray): Singular values.
    Vt (ndarray): Item latent factors.
    cosine_sim (ndarray): Cosine similarity matrix.
    output_dir (str): The directory where the models will be saved.
    """
    print("Output dir", output_dir)
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    joblib.dump(U, os.path.join(output_dir, 'user_factors.pkl'))
    joblib.dump(Sigma, os.path.join(output_dir, 'singular_values.pkl'))
    joblib.dump(Vt, os.path.join(output_dir, 'item_factors.pkl'))
    joblib.dump(cosine_sim, os.path.join(output_dir, 'cosine_similarity.pkl'))

    print(f"Models saved to {output_dir}")

# Sample data: User-Item interaction matrix (ratings or interactions)
def generate_sample_data():
    # Example user-item interaction matrix (5 users, 5 items)
    data = {
        'user1': [5, 0, 0, 1, 0],
        'user2': [4, 0, 0, 1, 0],
        'user3': [1, 1, 0, 5, 4],
        'user4': [0, 1, 5, 4, 0],
        'user5': [0, 0, 5, 4, 5]
    }
    df = pd.DataFrame(data)
    return df

# Sample product data (Product ID, Name, Category, Brand, Price)
def generate_product_data():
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

    return products, product_features

def main():
    # Generate sample data (user-item interaction matrix)
    rating_matrix = generate_sample_data()

    # Generate product data and product feature matrix
    products, product_features = generate_product_data()

    # Perform Matrix Factorization (SVD)
    U, Sigma, Vt = matrix_factorization_svd(rating_matrix, n_components=3)

    # Compute Content-Based Filtering (Cosine similarity)
    cosine_sim = content_based_filtering(product_features)

    # Define output directory to save models
    output_dir = '../models/hybrid_recommendation/'

    # Save the models to disk
    save_models(U, Sigma, Vt, cosine_sim, output_dir)

    # Example: Get recommendations for a user (e.g., user_id = 0)
    recommended_items = hybrid_recommendation(user_id=0, 
                                              rating_matrix=rating_matrix, 
                                              cosine_sim=cosine_sim, 
                                              U=U, 
                                              Sigma=Sigma, 
                                              Vt=Vt, 
                                              alpha=0.7)

    print("\nRecommended Items for User 0:", products.iloc[recommended_items]['name'].values)

# This block of code will run only if the script is executed directly
if __name__ == "__main__":
    main()
