import streamlit as st
from datetime import datetime
import requests
import pandas as pd

API_URL = "http://localhost:8000"

def analytics_tab():
    col1, col2 = st.columns(2)
    with col1:
        start_date = st.date_input("Start Date", datetime(2024, 8, 1))
    with col2:
        end_date = st.date_input("End Date", datetime(2024, 8, 5))

    if st.button("Get Analytics"):
        payload = {
            "start_date": start_date.isoformat(),  # JSON-serializable
            "end_date": end_date.isoformat()       # JSON-serializable
        }

        response = requests.post(f"{API_URL}/analytics/", json=payload)
        # st.write("Raw response:", response.text)  # optional debug

        if response.status_code == 200:
            response_data = response.json()

            data = {
                "Category": list(response_data.keys()),
                "Total": [response_data[cat]["total"] for cat in response_data],
                "Percentage": [response_data[cat]["percentage"] for cat in response_data]
            }

            df = pd.DataFrame(data).sort_values(by="Percentage", ascending=False)
            st.title("Expense Breakdown By Category")
            st.bar_chart(
                df.set_index("Category")['Percentage'],
                width='stretch'  # updated for deprecation
            )

            df["Total"] = df["Total"].map("{:.2f}".format)
            df["Percentage"] = df["Percentage"].map("{:.2f}".format)
            st.table(df)
        else:
            st.error(f"Failed to fetch analytics: {response.status_code}")
