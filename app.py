import streamlit as st
import requests
BASE_URL = "http://127.0.0.1:8000"

requests.get(f"{BASE_URL}/products")
requests.post(f"{BASE_URL}/products")
st.title("📦 Product Inventory System")

menu = st.sidebar.selectbox(
    "Choose Operation",
    [
        "Add Product",
        "View Products",
        "View Product By ID",
        "Update Product",
        "Delete Product"
    ]
)

# -----------------
# Add Product
# -----------------

if menu == "Add Product":

    st.header("Add Product")

    product_id = st.number_input("Product ID", min_value=1, step=1)
    name = st.text_input("Product Name")
    price = st.number_input("Price", min_value=0.0)
    quantity = st.number_input("Quantity", min_value=0)
    category = st.text_input("Category")

    if st.button("Add"):

        data = {
            "id": product_id,
            "name": name,
            "price": price,
            "quantity": quantity,
            "category": category
        }

        response = requests.post(
            f"{BASE_URL}/products",
            json=data
        )

        st.success(response.json()["message"])

# -----------------
# View Products
# -----------------

elif menu == "View Products":

    st.header("All Products")

    response = requests.get(f"{BASE_URL}/products")

    st.write(response.json())

# -----------------
# View Product By ID
# -----------------

elif menu == "View Product By ID":

    st.header("Search Product")

    product_id = st.number_input(
        "Enter Product ID",
        min_value=1,
        step=1
    )

    if st.button("Search"):

        response = requests.get(
            f"{BASE_URL}/products/{product_id}"
        )

        st.write(response.json())

# -----------------
# Update Product
# -----------------

elif menu == "Update Product":

    st.header("Update Product")

    product_id = st.number_input(
        "Product ID",
        min_value=1,
        step=1
    )

    name = st.text_input("New Name")
    price = st.number_input("New Price", min_value=0.0)
    quantity = st.number_input("New Quantity", min_value=0)
    category = st.text_input("New Category")

    if st.button("Update"):

        data = {
            "id": product_id,
            "name": name,
            "price": price,
            "quantity": quantity,
            "category": category
        }

        response = requests.put(
            f"{BASE_URL}/products/{product_id}",
            json=data
        )

        st.success(response.json()["message"])

# -----------------
# Delete Product
# -----------------

elif menu == "Delete Product":

    st.header("Delete Product")

    product_id = st.number_input(
        "Enter Product ID",
        min_value=1,
        step=1
    )

    if st.button("Delete"):

        response = requests.delete(
            f"{BASE_URL}/products/{product_id}"
        )

        st.success(response.json()["message"])