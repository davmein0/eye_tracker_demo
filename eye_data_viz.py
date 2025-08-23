import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import streamlit.components.v1 as components
import os

st.set_page_config(page_title="Eye Tracking Visualizer", layout="wide")
st.title("Eye Tracking Visualizer")

# Upload CSV
data_file = st.file_uploader("Upload eye tracking CSV", type="csv")

# Upload code file
code_file_path = os.path.join(os.getcwd(), "eye_data_viz.py")
print(f"Reading code from: {code_file_path}")

with open(code_file_path, "r") as f:
    code_content = f.read()

# if code_content:
#     st.code(code_content, language="python")

if data_file:
    df = pd.read_csv(data_file)

    st.write("Preview of uploaded data:")
    st.dataframe(df.head())
    st.write(df.columns)

    
    # Create HTML with overlay
    html_code = f"""
    <div style="color: white; position: relative; font-family: monospace; white-space: pre; border: 1px solid #ccc; padding: 10px;">
    <pre>{code_content}</pre>
    """

    # Overlay points
    for _, row in df.iterrows():
        html_code += f"""
        <div style="
            position: absolute;
            left: {row['x']}px;
            top: {row['y']}px;
            width: 8px;
            height: 8px;
            background-color: red;
            border-radius: 50%;
            opacity: 0.7;
        "></div>
        """

    html_code += "</div>"

    components.html(html_code, height=2600)

    # Dropdown to choose visualization
    viz = st.selectbox("Choose visualization", ["Heatmap", "Scanpath"])

    if viz == "Heatmap":
        st.subheader("Heatmap")
        fig, ax = plt.subplots(figsize=(8, 6))
        sns.kdeplot(
            x=df["x"],
            y=df["y"],
            fill=True,
            cmap="jet",
            thresh=0.05,
            levels=100,
            ax=ax
        )
        ax.invert_yaxis()  # match screen coords
        st.pyplot(fig)

    elif viz == "Scanpath":
        st.subheader("Scanpath")
        fig, ax = plt.subplots(figsize=(8, 6))
        ax.scatter(df["x"], df["y"], s=20, c="blue", alpha=0.7)
        ax.plot(df["x"], df["y"], c="black", alpha=0.5)
        ax.invert_yaxis()
        st.pyplot(fig)
else:
    st.info(" Upload a CSV file to get started.")