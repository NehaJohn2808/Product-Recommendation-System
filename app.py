import streamlit as st
import pandas as pd

df = pd.read_csv("products.csv")

st.title("Product Recommendation System")

option = st.radio(
    "Search By",
    ["Product Name", "Category"]
)

# -------------------
# Search By Product
# -------------------

if option == "Product Name":

    product = st.selectbox(
        "Select Product",
        df["ProductName"].unique()
    )

    if st.button("Recommend"):

        category = df[
            df["ProductName"] == product
        ]["Category"].values[0]

        recommendations = df[
            (df["Category"] == category)
            &
            (df["ProductName"] != product)
        ]

        st.subheader(
            f"Products similar to {product}"
        )

        st.dataframe(
            recommendations[
                ["ProductName","Category","Price"]
            ]
        )

# -------------------
# Search By Category
# -------------------

else:

    category = st.selectbox(
        "Select Category",
        df["Category"].unique()
    )

    if st.button("Show Products"):

        recommendations = df[
            df["Category"] == category
        ]

        st.subheader(
            f"Products in {category}"
        )

        st.dataframe(
            recommendations[
                ["ProductName","Price"]
            ]
        )