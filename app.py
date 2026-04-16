from flask import Flask, request, jsonify
import pickle
import pandas as pd

app = Flask(__name__)

# Load model
matrix, similarity = pickle.load(open("model.pkl", "rb"))

# Load product data
products = pd.read_csv("products.csv")

# Recommendation function
def recommend(user_id):
    if user_id not in matrix.index:
        return {"error": "User not found"}

    idx = list(matrix.index).index(user_id)
    scores = list(enumerate(similarity[idx]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)

    similar_user_idx = scores[1][0]
    similar_user = matrix.index[similar_user_idx]

    # Products bought by current user
    user_products = matrix.loc[user_id]
    user_products = user_products[user_products > 0].index.tolist()

    # Products bought by similar user
    recommended_products = matrix.loc[similar_user]
    recommended_products = recommended_products[recommended_products > 0].index.tolist()

    # Remove already purchased
    final_recommendations = [p for p in recommended_products if p not in user_products]

    if not final_recommendations:
        return {"message": "No new recommendations available"}

    # Convert IDs → Names
    product_names = products[
        products['product_id'].isin(final_recommendations)
    ]['product_name'].tolist()

    return {"recommendations": product_names}

# Home route
@app.route('/')
def home():
    return "API is running 🚀"

# Recommendation route
@app.route('/recommend', methods=['POST'])
def get_recommendations():
    try:
        data = request.json
        user_id = int(data['user_id'])

        print(f"Request received for user_id: {user_id}")

        result = recommend(user_id)

        return jsonify(result)

    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == '__main__':
    app.run(debug=True)