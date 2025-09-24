import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud

# Load data
df = pd.read_csv("metadata_cleaned.csv")

df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df['year'] = df['publish_time'].dt.year
df['abstract_word_count'] = df['abstract'].astype(str).str.split().str.len()

# Title and description
st.title("🦠 COVID-19 Research Explorer")
st.markdown("Explore trends in COVID-19 publications using metadata from the CORD-19 dataset.")

# Sidebar filters
year_range = st.slider("Select publication year range", int(df['year'].min()), int(df['year'].max()), (1997, 2012))
filtered_df = df[df['year'].between(year_range[0], year_range[1])]

# Show sample data
st.subheader("📄 Sample of Filtered Data")
st.dataframe(filtered_df[['title', 'journal', 'year', 'abstract_word_count']].head(10))

# Publications over time
st.subheader("📈 Publications Over Time")
if not df.empty and 'year' in df.columns:
    year_counts = filtered_df['year'].value_counts().sort_index()
    st.bar_chart(year_counts)
else:
    st.warning("Year data not available for plotting.")

# Top journals
st.subheader("🏛️ Top Journals")
top_journals = filtered_df['journal'].value_counts().head(10)
st.bar_chart(top_journals)

# Word cloud
st.subheader("☁️ Word Cloud of Paper Titles")
text = ' '.join(filtered_df['title'].dropna())
wordcloud = WordCloud(width=800, height=400, background_color='white').generate(text)
st.image(wordcloud.to_array(), use_container_width=True)

# Source distribution
st.subheader("📊 Source Distribution")
source_counts = filtered_df['source_x'].value_counts().head(10)
st.bar_chart(source_counts)

# Final reflections
st.subheader("🧾 Summary Report")

st.markdown("""
**Findings:**
- The dataset spans publications from as early as 1997 to recent years, with a surge in papers during the COVID-19 pandemic.
- PubMed Central (PMC) was the dominant source in the sample, contributing the majority of entries.
- Top journals included PLoSOne, NucleicAcidsRes and EmergInfectDis, reflecting key outlets for pandemic-related research.
- Word cloud analysis revealed frequent use of terms like “COVID-19,” “SARS-CoV-2,” “pandemic,” and “vaccine” in paper titles.
- Abstracts varied widely in length, suggesting a mix of brief reports and detailed studies.

**Challenges:**
- Initial data cleaning revealed many missing values and inconsistent formats, especially in date and abstract fields.
- The `SettingWithCopyWarning` required careful handling to avoid unintended behavior.
- Visualizations didn’t render at first due to variable scope and filtering issues—resolved by saving and reloading a cleaned CSV.

**Learning Reflections:**
- I deepened my understanding of pandas workflows, especially around missing data handling and datetime conversion.
- I learned how to build a responsive Streamlit app with filters, charts, and dynamic visuals.
- Debugging taught me the importance of validation, clean indexing, modular code, and lots of patience😅.
- This project reinforced the value of reproducibility and clarity in data storytelling.

""")
