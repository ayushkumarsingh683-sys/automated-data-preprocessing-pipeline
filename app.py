import json
import os
import pandas as pd
import streamlit as st
from pipeline import DataPipeline  # Importing the class we built earlier

# Set up the web page title and layout
st.set_page_config(page_title="AI Data Pipeline", layout="wide")

st.title("🚀 Automated Data Preprocessing Pipeline")
st.markdown(
    "Transform raw, messy enterprise datasets into clean, AI-ready formats instantly."
)

# Sidebar for Configuration Settings
st.sidebar.header("⚙️ Pipeline Configuration")

# Let the user choose the Imputation and Scaling strategies dynamically
impute_strat = st.sidebar.selectbox(
    "Missing Value Strategy", options=["median", "mean"]
)
scaling_strat = st.sidebar.selectbox(
    "Feature Scaling Strategy", options=["standard", "none"]
)

# File Uploader component in the main area
uploaded_file = st.file_uploader("Upload your raw dataset (CSV)", type=["csv"])

if uploaded_file is not None:
    # Read and display the uploaded raw data
    raw_df = pd.read_csv(uploaded_file)

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📊 Raw Data Preview")
        st.dataframe(raw_df.head(10))
        st.caption(f"Original Shape: {raw_df.shape[0]} rows, {raw_df.shape[1]} columns")

    # Automatically identify numerical and categorical columns from the uploaded file
    num_cols = list(raw_df.select_dtypes(include=["number"]).columns)
    cat_cols = list(raw_df.select_dtypes(include=["object", "category"]).columns)

    # Dynamically update a temporary config dictionary
    runtime_config = {
        "drop_columns": [],
        "numerical_features": num_cols,
        "categorical_features": cat_cols,
        "impute_strategy": impute_strat,
        "scaling_strategy": scaling_strat,
    }

    # Save this runtime configuration to a temporary JSON file for our pipeline to read
    with open("temp_config.json", "w") as f:
        json.dump(runtime_config, f)

    # Save the uploaded file temporarily so our pipeline can access it via path
    raw_df.to_csv("temp_raw.csv", index=False)

    # Trigger Pipeline Processing on Button Click
    if st.button("🧼 Run Automation Pipeline", type="primary"):
        with st.spinner("Processing data, please wait..."):
            try:
                # Instantiate our existing DataPipeline class using the temp config
                pipeline = DataPipeline("temp_config.json")

                # Run the pipeline engineering process
                cleaned_df = pipeline.run_pipeline("temp_raw.csv", "temp_clean.csv")

                with col2:
                    st.subheader("✨ AI-Ready Data Preview")
                    st.dataframe(cleaned_df.head(10))
                    st.caption(
                        f"Processed Shape: {cleaned_df.shape[0]} rows, {cleaned_df.shape[1]} columns"
                    )

                # Add a download button for the processed file
                with open("temp_clean.csv", "rb") as file:
                    st.download_button(
                        label="📥 Download Clean Dataset",
                        data=file,
                        file_name="clean_dataset.csv",
                        mime="text/csv",
                    )
                st.success("Pipeline executed and file ready for download!")

            except Exception as e:
                st.error(f"An error occurred during pipeline execution: {e}")

            finally:
                # Clean up the temporary files created during runtime
                for temp_file in ["temp_config.json", "temp_raw.csv", "temp_clean.csv"]:
                    if os.path.exists(temp_file):
                        os.remove(temp_file)
else:
    st.info("💡 Please upload a CSV file to get started.")