{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "063843d6-4fbe-4d61-93c2-c388708b6366",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Defaulting to user installation because normal site-packages is not writeable\n",
      "Requirement already satisfied: pandas in c:\\programdata\\anaconda3\\lib\\site-packages (2.3.3)\n",
      "Requirement already satisfied: openpyxl in c:\\programdata\\anaconda3\\lib\\site-packages (3.1.5)\n",
      "Requirement already satisfied: numpy>=1.26.0 in c:\\programdata\\anaconda3\\lib\\site-packages (from pandas) (2.3.5)\n",
      "Requirement already satisfied: python-dateutil>=2.8.2 in c:\\programdata\\anaconda3\\lib\\site-packages (from pandas) (2.9.0.post0)\n",
      "Requirement already satisfied: pytz>=2020.1 in c:\\programdata\\anaconda3\\lib\\site-packages (from pandas) (2025.2)\n",
      "Requirement already satisfied: tzdata>=2022.7 in c:\\programdata\\anaconda3\\lib\\site-packages (from pandas) (2025.2)\n",
      "Requirement already satisfied: et-xmlfile in c:\\programdata\\anaconda3\\lib\\site-packages (from openpyxl) (2.0.0)\n",
      "Requirement already satisfied: six>=1.5 in c:\\programdata\\anaconda3\\lib\\site-packages (from python-dateutil>=2.8.2->pandas) (1.17.0)\n"
     ]
    }
   ],
   "source": [
    "!pip install pandas openpyxl\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 2,
   "id": "5edff535-a763-4066-8809-228cec847936",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Writing data_cleaner.py\n"
     ]
    }
   ],
   "source": [
    "%%writefile data_cleaner.py\n",
    "import streamlit as st\n",
    "import pandas as pd\n",
    "import numpy as np\n",
    "\n",
    "# 1. सॉफ्टवेयर का नाम और डिज़ाइन\n",
    "st.set_page_config(page_title=\"AI Data Cleaner\", page_icon=\"🧹\", layout=\"centered\")\n",
    "st.title(\"🧹 Industry-Grade Auto Data Cleaner\")\n",
    "st.write(\"Created by M.Sc. Math & Computing Student\")\n",
    "\n",
    "st.markdown(\"---\")\n",
    "\n",
    "# 2. फाइल अपलोड करने का ऑप्शन\n",
    "uploaded_file = st.file_uploader(\"Upload your messy Excel or CSV file:\", type=[\"csv\", \"xlsx\"])\n",
    "\n",
    "if uploaded_file is not None:\n",
    "    # फाइल को रीड करना\n",
    "    if uploaded_file.name.endswith('.csv'):\n",
    "        df = pd.read_csv(uploaded_file)\n",
    "    else:\n",
    "        df = pd.read_excel(uploaded_file)\n",
    "        \n",
    "    st.subheader(\"📊 Original Messy Data Preview:\")\n",
    "    st.dataframe(df.head(5)) # पहले 5 Rows दिखाना\n",
    "    \n",
    "    # डेटा की कमियां ढूंढना\n",
    "    missing_count = df.isnull().sum().sum()\n",
    "    duplicate_count = df.duplicated().sum()\n",
    "    \n",
    "    st.warning(f\"Found {missing_count} Missing Values and {duplicate_count} Duplicate Rows!\")\n",
    "\n",
    "    # 3. क्लीनिंग बटन और मैथ लॉजिक\n",
    "    if st.button(\"🧼 Start Auto-Cleaning\"):\n",
    "        # लॉजिक 1: डुप्लिकेट रो हटाना\n",
    "        df_cleaned = df.drop_duplicates()\n",
    "        \n",
    "        # लॉजिक 2: खाली जगहों को मैथ (Mean) से भरना\n",
    "        for col in df_cleaned.columns:\n",
    "            if df_cleaned[col].dtype in [np.float64, np.int64]:\n",
    "                df_cleaned[col] = df_cleaned[col].fillna(df_cleaned[col].mean())\n",
    "            else:\n",
    "                df_cleaned[col] = df_cleaned[col].fillna(\"Unknown\")\n",
    "                \n",
    "        st.success(\"✨ Data Cleaned Successfully!\")\n",
    "        st.subheader(\"✅ Cleaned Data Preview:\")\n",
    "        st.dataframe(df_cleaned.head(5))\n",
    "        \n",
    "        # 4. साफ डेटा डाउनलोड करने का बटन\n",
    "        csv = df_cleaned.to_csv(index=False).encode('utf-8')\n",
    "        st.download_button(\n",
    "            label=\"📥 Download Cleaned Data CSV\",\n",
    "            data=csv,\n",
    "            file_name=\"cleaned_industry_data.csv\",\n",
    "            mime=\"text/csv\"\n",
    "        )\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "7d1d825f-9d8c-492a-842e-b165282d729e",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python [conda env:anaconda3]",
   "language": "python",
   "name": "conda-env-anaconda3-py"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.13.9"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
