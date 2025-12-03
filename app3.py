import streamlit as st
import networkx as nx
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Graph Visualization App", layout="wide")

# --------------------------
# SIDEBAR
# --------------------------
page = st.sidebar.selectbox(
    "Select Page",
    ["Page 1 - Group Members", "Page 2 - Graph Visualization"]
)

# --------------------------
# PAGE 1 — GROUP MEMBERS
# --------------------------
if page == "Page 1 - Group Members":
    st.title("Group Members")

    members = [
        {
            "name": "Tsabila Azka Amalina",
            "student_id": "021202500008",
            "role": "Project Leader",
            "photo": "azka.jpeg"
        },
        {
            "name": "Shilvia Novicha Silitonga",
            "student_id": "021202500030",
            "role": "Data Visualization",
            "photo": "silvia.jpeg"
        },
        {
            "name": "Nana Azizah Azis",
            "student_id": "021202500015",
            "role": "Graph Theory Analyst",
            "photo": "nana.jpeg"
        }
    ]

    cols = st.columns(3)

    for col, m in zip(cols, members):
        with col:
            st.image(m["photo"], width=230)
            st.subheader(m["name"])
            st.write(f"**Student ID:** {m['student_id']}")
            st.write(f"**Role:** {m['role']}")


# --------------------------
# PAGE 2 — GRAPH BASIC
# --------------------------
elif page == "Page 2 - Graph Visualization":
    st.title("Graph Visualization")

    st.subheader("Create Your Graph")

    num_nodes = st.number_input("Number of Nodes", min_value=1, value=5)
    num_edges = st.number_input("Number of Random Edges", min_value=0, value=4)

    if st.button("Generate Graph"):
        G = nx.gnm_random_graph(num_nodes, num_edges)

        # Draw Graph
        fig, ax = plt.subplots()
        nx.draw(G, with_labels=True, node_color="lightblue", node_size=800, ax=ax)
        st.pyplot(fig)

        # Degree Table
        degrees = dict(G.degree())
        st.subheader("Degree of Each Node")
        st.write(pd.DataFrame({"Node": list(degrees.keys()),
                               "Degree": list(degrees.values())}))

        # Adjacency Matrix
        st.subheader("Adjacency Matrix")
        st.write(nx.to_pandas_adjacency(G))


