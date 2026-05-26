import streamlit as st
import pandas as pd
import numpy as np

# 1. सॉफ्टवेयर का नाम और डिज़ाइन
st.set_page_config(page_title="AI Data Cleaner", page_icon="🧹", layout="centered")
st.title("🧹 Industry-Grade Auto Data Cleaner")
st.write("Created by vimal-kumar-bhu | M.Sc. Math & Computing Student")

st.markdown("---")

# 2. फाइल अपलोड करने का ऑप्शन
uploaded_file = st.file_uploader("Upload your messy Excel or CSV file:", type=["csv", "xlsx"])

if uploaded_file is not None:
    # फाइल को रीड करना
    if uploaded_file.name.endswith('.csv'):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)
        
    st.subheader("📊 Original Messy Data Preview:")
    st.dataframe(df.head(5)) # पहले 5 Rows दिखाना
    
    # डेटा की कमियां ढूंढना
    missing_count = df.isnull().sum().sum()
    duplicate_count = df.duplicated().sum()
    
    st.warning(f"Found {missing_count} Missing Values and {duplicate_count} Duplicate Rows!")

    # 3. क्लीनिंग बटन और मैथ लॉजिक
    if st.button("🧼 Start Auto-Cleaning"):
        # लॉजिक 1: डुप्लिकेट रो हटाना
        df_cleaned = df.drop_duplicates()
        
        # लॉजिक 2: खाली जगहों को मैथ (Mean) से भरना
        for col in df_cleaned.columns:
            if df_cleaned[col].dtype in [np.float64, np.int64]:
                df_cleaned[col] = df_cleaned[col].fillna(df_cleaned[col].mean())
            else:
                df_cleaned[col] = df_cleaned[col].fillna("Unknown")
                
        st.success("✨ Data Cleaned Successfully!")
        st.subheader("✅ Cleaned Data Preview:")
        st.dataframe(df_cleaned.head(5))
        
        # 4. साफ डेटा डाउनलोड करने का बटन
        csv = df_cleaned.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 Download Cleaned Data CSV",
            data=csv,
            file_name="cleaned_industry_data.csv",
            mime="text/csv"
        )
