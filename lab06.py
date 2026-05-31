import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
df = pd.read_csv("Iris.csv")

counts = df['Species'].value_counts()
fig = go.Figure(data=[go.Pie(labels=counts.index, values=counts.values, hole=0.4)])
fig.update_traces(textinfo='percent+label', rotation=140)
fig.update_layout(title_text="Species Distribution")
fig.show()