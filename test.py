import pandas as pd
import numpy as np
import plotly.express as px
gi
# Simulated dataset
festivals = ["Diwali", "Christmas", "Eid", "New Year", "Holi", "Pongal"]
attendance = [350, 420, 280, 500, 450, 300]

df = pd.DataFrame({"Festival": festivals, "Attendance": attendance})

# Create interactive bar chart
fig = px.bar(df, x="Festival", y="Attendance", color="Attendance",
             title="Attendance vs Festivals / Social Gatherings",
             text="Attendance", color_continuous_scale="viridis")

fig.update_traces(texttemplate='%{text}', textposition='outside')
fig.update_layout(yaxis=dict(title="Number of Attendees"),
                  xaxis=dict(title="Festival / Social Gathering"))

fig.show()
