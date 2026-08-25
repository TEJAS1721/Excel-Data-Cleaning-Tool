import io
import pandas as pd
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Excel & CSV Data Cleaning Tool",
    page_icon="🧹",
    layout="wide"
)

st.title("🧹 Excel & CSV Data Cleaning Tool")
st.write("Upload your dataset to inspect, clean, and download your data.")

# 1. File Upload
uploaded_file = st.file_uploader(
    "Upload a CSV or Excel file", 
    type=["csv", "xlsx", "xls"]
)

if uploaded_file is not None:
    try:
        # Load data based on file type
        if uploaded_file.name.endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)
            
        st.subheader("📋 Original Data Preview")
        st.dataframe(df.head())
        st.write(f"**Dimensions:** {df.shape[0]} rows, {df.shape[1]} columns")

        # Create a working copy for transformations
        cleaned_df = df.copy()

        st.divider()
        st.subheader("🛠️ Cleaning Options")

        col1, col2 = st.columns(2)

        # 2. Duplicate Removal
        with col1:
            st.markdown("### 1. Remove Duplicates")
            duplicate_count = cleaned_df.duplicated().sum()
            st.info(f"Detected **{duplicate_count}** duplicate rows.")

            if duplicate_count > 0:
                if st.button("Remove Duplicate Rows"):
                    cleaned_df = cleaned_df.drop_duplicates()
                    st.success(f"Removed {duplicate_count} duplicate rows!")

        # 3. Missing Value Handling
        with col2:
            st.markdown("### 2. Handle Missing Values")
            missing_count = cleaned_df.isna().sum().sum()
            st.info(f"Total missing values across dataset: **{missing_count}**")

            if missing_count > 0:
                # Select action for missing values
                action = st.selectbox(
                    "Choose how to handle missing values:",
                    [
                        "Do nothing",
                        "Drop rows with missing values",
                        "Fill missing values with 0",
                        "Fill missing values with Mean (Numeric columns only)",
                        "Fill missing values with Median (Numeric columns only)",
                        "Fill missing values with Mode"
                    ]
                )

                if st.button("Apply Missing Value Fix"):
                    if action == "Drop rows with missing values":
                        cleaned_df = cleaned_df.dropna()
                        st.success("Dropped rows containing missing values.")

                    elif action == "Fill missing values with 0":
                        cleaned_df = cleaned_df.fillna(0)
                        st.success("Filled missing values with 0.")

                    elif action == "Fill missing values with Mean (Numeric columns only)":
                        num_cols = cleaned_df.select_dtypes(include=["number"]).columns
                        cleaned_df[num_cols] = cleaned_df[num_cols].fillna(cleaned_df[num_cols].mean())
                        st.success("Filled numeric missing values with mean.")

                    elif action == "Fill missing values with Median (Numeric columns only)":
                        num_cols = cleaned_df.select_dtypes(include=["number"]).columns
                        cleaned_df[num_cols] = cleaned_df[num_cols].fillna(cleaned_df[num_cols].median())
                        st.success("Filled numeric missing values with median.")

                    elif action == "Fill missing values with Mode":
                        for col in cleaned_df.columns:
                            if not cleaned_df[col].mode().empty:
                                cleaned_df[col] = cleaned_df[col].fillna(cleaned_df[col].mode()[0])
                        st.success("Filled missing values with column modes.")

        st.divider()

        # Cleaned Data Preview
        st.subheader("✨ Cleaned Data Preview")
        st.dataframe(cleaned_df.head())
        st.write(f"**New Dimensions:** {cleaned_df.shape[0]} rows, {cleaned_df.shape[1]} columns")

        # 4. Export Options
        st.subheader("📥 Download Cleaned Data")
        export_col1, export_col2 = st.columns(2)

        # Download as CSV
        with export_col1:
            csv_data = cleaned_df.to_csv(index=False).encode("utf-8")
            st.download_button(
                label="Download as CSV",
                data=csv_data,
                file_name="cleaned_data.csv",
                mime="text/csv"
            )

        # Download as Excel
        with export_col2:
            output = io.BytesIO()
            with pd.ExcelWriter(output, engine="openpyxl") as writer:
                cleaned_df.to_excel(writer, index=False, sheet_name="CleanedData")
            excel_data = output.getvalue()
            st.download_button(
                label="Download as Excel",
                data=excel_data,
                file_name="cleaned_data.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )

    except Exception as e:
        st.error(f"An error occurred while processing the file: {e}")

else:
    st.info("Please upload a file to begin data cleaning.")
