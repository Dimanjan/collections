import os
import joblib
import numpy as np
import pandas as pd
from sklearn.decomposition import TruncatedSVD
from sklearn.metrics import mean_squared_error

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

# Function to save the models to disk
def save_models(U, Sigma, Vt, output_dir):
    """
    Save the matrix factorization models (U, Sigma, Vt) to disk in the specified directory.

    Parameters:
    U (ndarray): User latent factors.
    Sigma (ndarray): Singular values.
    Vt (ndarray): Item latent factors.
    output_dir (str): The directory where the models will be saved.
    """
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    joblib.dump(U, os.path.join(output_dir, 'user_factors.pkl'))
    joblib.dump(Sigma, os.path.join(output_dir, 'singular_values.pkl'))
    joblib.dump(Vt, os.path.join(output_dir, 'item_factors.pkl'))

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

def matrix_fator():
    # Generate sample data (user-item interaction matrix)
    rating_matrix = generate_sample_data()

    # Perform Matrix Factorization (SVD)
    U, Sigma, Vt = matrix_factorization_svd(rating_matrix, n_components=3)

    # Define output directory to save models
    output_dir = '../models/matrix_factorization/'

    # Save the models to disk
    save_models(U, Sigma, Vt, output_dir)

    # Example: Reconstruct the rating matrix (optional)
    reconstructed_matrix = np.dot(U, np.dot(Sigma, Vt))
    print("\nReconstructed Rating Matrix:")
    print(reconstructed_matrix)

    # Calculate RMSE (Root Mean Squared Error) to evaluate the reconstruction
    mse = mean_squared_error(rating_matrix, reconstructed_matrix)
    rmse = np.sqrt(mse)
    print(f"\nReconstruction RMSE: {rmse}")

# This block of code will run only if the script is executed directly
if __name__ == "__main__":
    matrix_fator()




