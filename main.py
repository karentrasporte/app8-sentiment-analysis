import streamlit as st
import plotly.express as px
from nltk.sentiment import SentimentIntensityAnalyzer
from pathlib import Path

analyzer = SentimentIntensityAnalyzer()

directory = Path('diary')
neg = []
pos = []
dates = []
pos_dict = {}
for file_path in sorted(directory.glob('*.txt')):
    with open(file_path, 'r') as file:
        file_text = file.read()
    scores = analyzer.polarity_scores(file_text)
    pos.append(scores['pos'])
    neg.append(scores['neg'])
    date = file_path.stem
    dates.append(date)
    print(scores,date)

st.title("My Diary Tone Analysis")
st.subheader("Positivity")

pos_figure = px.line(x=dates, y=pos, labels={"x": "Dates", "y": "Positivity"})
st.plotly_chart(pos_figure)

st.subheader("Negativity")
neg_figure = px.line(x=dates, y=neg, labels={"x": "Dates", "y": "Negativity"})
st.plotly_chart(neg_figure)