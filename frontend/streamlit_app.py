
import streamlit as st
import requests

st.set_page_config(
    page_title="SuperKart Sales Forecast",
    layout="centered"
)

st.title("SuperKart Sales Forecast")
st.write("Enter the product and store characteristics to generate a sales prediction.")

# Backend API URL
API_URL = "http://backend:5000/predict"

product_weight = st.number_input(
    "Product Weight",
    min_value=0.0,
    value=12.0
)

product_sugar_content = st.selectbox(
    "Product Sugar Content",
    ["Low Sugar", "Regular", "No Sugar"]
)

product_allocated_area = st.number_input(
    "Product Allocated Area",
    min_value=0.0,
    max_value=1.0,
    value=0.05,
    format="%.3f"
)

product_mrp = st.number_input(
    "Product MRP",
    min_value=0.0,
    value=150.0
)

store_size = st.selectbox(
    "Store Size",
    ["High", "Medium", "Small"]
)

store_location_city_type = st.selectbox(
    "Store Location City Type",
    ["Tier 1", "Tier 2", "Tier 3"]
)

store_type = st.selectbox(
    "Store Type",
    [
        "Departmental Store",
        "Supermarket Type1",
        "Supermarket Type2",
        "Food Mart"
    ]
)

product_id_char = st.selectbox(
    "Product ID Prefix",
    ["FD", "NC", "DR"]
)

store_age_years = st.number_input(
    "Store Age (Years)",
    min_value=0,
    value=16
)

product_type_category = st.selectbox(
    "Product Type Category",
    ["Perishables", "Non Perishables"]
)

if st.button("Predict Sales"):

    input_data = {
        "Product_Weight": product_weight,
        "Product_Sugar_Content": product_sugar_content,
        "Product_Allocated_Area": product_allocated_area,
        "Product_MRP": product_mrp,
        "Store_Size": store_size,
        "Store_Location_City_Type": store_location_city_type,
        "Store_Type": store_type,
        "Product_Id_char": product_id_char,
        "Store_Age_Years": store_age_years,
        "Product_Type_Category": product_type_category
    }

    try:
        response = requests.post(
            API_URL,
            json=input_data
        )

        if response.status_code == 200:
            prediction = response.json()["prediction"]

            st.success(
                f"Predicted Product-Store Sales Total: {prediction:.2f}"
            )

        else:
            st.error(
                f"Prediction failed: {response.text}"
            )

    except Exception as e:
        st.error(
            f"Could not connect to backend API: {e}"
        )
