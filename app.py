import streamlit as st
import pandas as pd
import mysql.connector

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Garden@84",
    database="ipl_auction"
)

# Fetch all players
df = pd.read_sql("SELECT * FROM teams", conn)

st.title("IPL Teams Deep Analysis")
st.dataframe(df)

# Team summary
summary_df = pd.read_sql("""
SELECT 
    franchise,
    COUNT(*) AS total_players,
    SUM(CASE WHEN nationality='Overseas' THEN 1 ELSE 0 END) AS overseas_players,
    MAX(empty_overseas_slots) AS empty_overseas_slots,
    MAX(empty_overall_slots) AS empty_overall_slots,
    MAX(estimated_purse) AS estimated_purse
FROM teams
GROUP BY franchise
""", conn)

st.subheader("Team Summary")
st.dataframe(summary_df)

# Visualizations
st.subheader("Estimated Purse Comparison")
st.bar_chart(summary_df.set_index('franchise')['estimated_purse'])

st.subheader("Overseas Players Comparison")
st.bar_chart(summary_df.set_index('franchise')['overseas_players'])
