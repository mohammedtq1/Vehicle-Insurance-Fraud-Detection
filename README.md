# Vehicle Insurance Claim Fraud Detection

## Project Overview
This project is an end-to-end Machine Learning solution designed to detect fraudulent vehicle insurance claims. It includes full Exploratory Data Analysis (EDA), feature engineering, model training, and a web-based user interface.

## Project Structure
- **Notebook & Dataset:** Contains the raw data and the Jupyter Notebook used for EDA, data preprocessing, and comparing different classification models.
- **FastAPI_Project:** Contains the backend code (`app.py`) and the saved machine learning models (`.pkl` files) using FastAPI.
- **Streamlit_Project:** Contains the frontend application (`ui.py`) built with Streamlit to interact with the backend API and predict fraud easily.

## How to Run
1. Run the FastAPI backend: `uvicorn app:app --reload`
2. Run the Streamlit frontend: `streamlit run ui.py`

## Technologies Used
- Python (Pandas, Scikit-Learn)
- FastAPI
- Streamlit
- Machine Learning Classification Algorithms