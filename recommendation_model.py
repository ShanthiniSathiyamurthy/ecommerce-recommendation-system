import pandas as pd
import pickle
from sklearn.metrics.pairwise import cosine_similarity

# Load data
products = pd.read_csv("products.csv")
users = pd.read_csv("user_data.csv")

# Create user-product matrix
matrix = users.pivot_table(index='user_id', columns='product_id', aggfunc=len, fill_value=0)

# Similarity
similarity = cosine_similarity(matrix)

# Save model
pickle.dump((matrix, similarity), open("model.pkl", "wb"))

print("Model trained and saved!")