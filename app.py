import streamlit as st
import plotly.graph_objects as go
import numpy as np

st.set_page_config(page_title="ArtMorph Studio", page_icon="🎨", layout="wide")

st.markdown("""
    <style>
    .stApp {
        background: radial-gradient(circle, #1f1c2c 0%, #0f0c29 100%);
        color: white;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🎨 ArtMorph: Generative Mandala & Geometric Art Studio")
st.write("Adjust symmetry, petals, and neon palettes to generate mathematical art in real time.")

st.sidebar.header("🖌️ Art Design Controls")
petals = st.sidebar.slider("Number of Symmetry Petals", 3, 24, 12)
layers = st.sidebar.slider("Pattern Layers", 2, 10, 5)
twist = st.sidebar.slider("Spiral Twist Angle", 0.0, 5.0, 1.5)
palette = st.sidebar.selectbox("Color Theme", ["Cyber Neon", "Royal Gold", "Ocean Breeze", "Sunset Fire"])

colors_map = {
    "Cyber Neon": ["#FF007F", "#00F5D4", "#7B2CBF", "#FEE440"],
    "Royal Gold": ["#FFD700", "#FFA500", "#FF6347", "#FFF8DC"],
    "Ocean Breeze": ["#00B4D8", "#90E0EF", "#0077B6", "#CAF0F8"],
    "Sunset Fire": ["#FF4E50", "#FC913A", "#F9D423", "#EDE574"]
}
selected_colors = colors_map[palette]

theta = np.linspace(0, 2 * np.pi, 1000)
fig = go.Figure()

for i in range(1, layers + 1):
    r = (i * 1.5) + np.sin(petals * theta + (i * twist)) * (0.8 + i * 0.15)
    x = r * np.cos(theta)
    y = r * np.sin(theta)
    color = selected_colors[i % len(selected_colors)]
    
    fig.add_trace(go.Scatter(
        x=x, y=y,
        mode='lines',
        line=dict(color=color, width=2.5),
        name=f"Layer {i}"
    ))

fig.update_layout(
    xaxis=dict(visible=False, scaleanchor="y", scaleratio=1),
    yaxis=dict(visible=False),
    paper_bgcolor='rgba(0,0,0,0)',
    plot_bgcolor='rgba(0,0,0,0)',
    showlegend=False,
    height=600,
    margin=dict(l=0, r=0, t=0, b=0)
)

st.plotly_chart(fig, use_container_width=True)
