import streamlit as st

st.title("CORD-19 Data Explorer")
st.write("Explore COVID-19 research metadata")

year_range = st.slider("Select year range", 2019, 2022, (2020, 2021))
filtered_df = df[df['year'].between(year_range[0], year_range[1])]

st.write(f"Showing {len(filtered_df)} papers from {year_range[0]} to {year_range[1]}")
st.dataframe(filtered_df[['title', 'journal', 'year']].head(10))

# You can add matplotlib charts using st.pyplot()