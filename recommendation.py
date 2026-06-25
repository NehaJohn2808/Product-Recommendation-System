import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

df = pd.read_csv("products.csv")

# Create User-Product Matrix
user_product = pd.crosstab(df['UserID'], df['ProductID'])

# Similarity Matrix
similarity = cosine_similarity(user_product)

similarity_df = pd.DataFrame(
    similarity,
    index=user_product.index,
    columns=user_product.index
)

def recommend_products(user_id):

    similar_users = similarity_df[user_id].sort_values(
        ascending=False
    )[1:]

    nearest_user = similar_users.index[0]

    user_products = set(
        df[df['UserID']==user_id]['ProductID']
    )

    nearest_products = set(
        df[df['UserID']==nearest_user]['ProductID']
    )

    recommended_ids = nearest_products - user_products

    recommendations = df[
        df['ProductID'].isin(recommended_ids)
    ][['ProductName','Category','Price']].drop_duplicates()

    return recommendations