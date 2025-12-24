import streamlit as st
from analyst import *

st.set_page_config(
    page_title="EDA Data Analyst",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown(
    """
    <style>
    .stApp {
        background-color: #0B1C2D;
        color: #E6EDF3;
    }
    [data-testid="stSidebar"] {
        background-color: #0F2A44;
    }
    h1, h2, h3, h4, h5, h6, p, span, label {
        color: #E6EDF3 !important;
    }
    button {
        background-color: #1F6FEB !important;
        color: white !important;
        border-radius: 6px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <h1 style="text-align:center;">📊 EDA Data Analyst</h1>
    <p style="text-align:center; color:#9FB3C8;">
        Exploratory Data Analysis Web App
    </p>
    """,
    unsafe_allow_html=True
)

st.sidebar.header("⚙️ Configuration")

uploaded = st.sidebar.file_uploader(
    "Upload dataset (CSV / Excel / JSON)",
    type=["csv", "xls", "xlsx", "json"]
)

if not uploaded:
    st.info("Upload a dataset from the sidebar to begin")
    st.stop()

df = load_data(uploaded)

with st.expander("📄 Preview Dataset"):
    st.dataframe(df.head())

numeric_cols = df.select_dtypes(include="number").columns.tolist()
categorical_cols = df.select_dtypes(exclude="number").columns.tolist()

st.sidebar.markdown("---")

analysis_type = st.sidebar.selectbox(
    "Analysis Category",
    [
        "Dataset Overview",
        "Numeric Analysis",
        "Categorical Analysis",
        "Relationship Analysis"
    ]
)

analysis_option = None
num_col = None
cat_col = None
x = None
y = None

if analysis_type == "Dataset Overview":
    analysis_option = st.sidebar.selectbox(
        "Choose Analysis",
        ["Dataset Summary", "Missing Values", "Data Types"]
    )

elif analysis_type == "Numeric Analysis":
    if not numeric_cols:
        st.sidebar.warning("No numeric columns available")
        st.stop()

    analysis_option = st.sidebar.selectbox(
        "Choose Analysis",
        ["Numeric Summary", "Histogram", "Boxplot"]
    )
    num_col = st.sidebar.selectbox("Select Numeric Column", numeric_cols)

elif analysis_type == "Categorical Analysis":
    if not categorical_cols:
        st.sidebar.warning("No categorical columns available")
        st.stop()

    analysis_option = st.sidebar.selectbox(
        "Choose Analysis",
        ["Top Values", "Distribution"]
    )
    cat_col = st.sidebar.selectbox("Select Categorical Column", categorical_cols)

elif analysis_type == "Relationship Analysis":
    if len(numeric_cols) < 2:
        st.sidebar.warning("Need at least two numeric columns")
        st.stop()

    analysis_option = st.sidebar.selectbox(
        "Choose Analysis",
        ["Scatter Plot", "Correlation Matrix"]
    )

    if analysis_option == "Scatter Plot":
        x = st.sidebar.selectbox("X Axis", numeric_cols)
        y = st.sidebar.selectbox(
            "Y Axis",
            [c for c in numeric_cols if c != x]
        )

run = st.sidebar.button("▶ Run Analysis", use_container_width=True)

st.markdown("## 📈 Analysis Output")

if run:
    if analysis_type == "Dataset Overview":
        if analysis_option == "Dataset Summary":
            st.dataframe(dataset_summary(df))
        elif analysis_option == "Missing Values":
            st.dataframe(missing_values(df))
        elif analysis_option == "Data Types":
            st.dataframe(data_types(df))

    elif analysis_type == "Numeric Analysis":
        if analysis_option == "Numeric Summary":
            st.dataframe(numeric_summary(df))
        elif analysis_option == "Histogram":
            st.pyplot(histogram(df, num_col))
        elif analysis_option == "Boxplot":
            st.pyplot(boxplot(df, num_col))

    elif analysis_type == "Categorical Analysis":
        if analysis_option == "Top Values":
            st.dataframe(categorical_top(df, cat_col))
        elif analysis_option == "Distribution":
            st.pyplot(categorical_distribution(df, cat_col))

    elif analysis_type == "Relationship Analysis":
        if analysis_option == "Scatter Plot":
            st.pyplot(scatter_plot(df, x, y))
        elif analysis_option == "Correlation Matrix":
            st.dataframe(correlation_matrix(df))
else:
    st.info("Select analysis options from the sidebar and click Run Analysis")
