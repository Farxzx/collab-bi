import streamlit as st
import pandas as pd
import plotly.express as px

from streamlit_autorefresh import st_autorefresh

from utils.analytics import load_data, get_summary

from utils.supabase_client import (
    get_messages,
    add_message,
    register_analyst,
    get_active_analysts,
    update_analyst_presence,
)


# ---------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------

st.set_page_config(
    page_title="CollabBI",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ---------------------------------------------------
# AUTO REFRESH
# ---------------------------------------------------

st_autorefresh(
    interval=30000,
    key="collabbi_refresh"
)


# ---------------------------------------------------
# CUSTOM CSS
# ---------------------------------------------------

st.markdown(
    """
    <style>
        .main {
            padding-top: 1rem;
        }

        .block-container {
            padding-top: 2rem;
        }

        h1 {
            font-size: 2.5rem;
        }
    </style>
    """,
    unsafe_allow_html=True
)


# ---------------------------------------------------
# HEADER
# ---------------------------------------------------

st.title("📊 CollabBI")

st.markdown(
    "### Real-Time Collaborative Analytics Workspace"
)

st.write(
    "Explore business data, monitor performance, "
    "and collaborate with other analysts in real time."
)

st.divider()


# ---------------------------------------------------
# LOAD DATA
# ---------------------------------------------------

DATA_PATH = "data/sales.csv"


try:

    df = load_data(DATA_PATH)


    # ---------------------------------------------------
    # SIDEBAR FILTERS
    # ---------------------------------------------------

    st.sidebar.title("🔎 Analytics Filters")

    st.sidebar.info(
        "Use the filters below to explore the dataset."
    )


    # Category filter

    if "Category" in df.columns:

        categories = st.sidebar.multiselect(
            "Select Category",
            options=sorted(df["Category"].unique()),
            default=sorted(df["Category"].unique())
        )

        filtered_df = df[
            df["Category"].isin(categories)
        ]

    else:

        filtered_df = df.copy()


    # ---------------------------------------------------
    # KPI METRICS
    # ---------------------------------------------------

    summary = get_summary(filtered_df)

    col1, col2, col3 = st.columns(3)


    with col1:

        st.metric(
            label="💰 Total Sales",
            value=f"${summary['total_sales']:,.2f}"
        )


    with col2:

        st.metric(
            label="📈 Total Profit",
            value=f"${summary['total_profit']:,.2f}"
        )


    with col3:

        st.metric(
            label="🛒 Total Orders",
            value=f"{summary['total_orders']:,}"
        )


    st.divider()


    # ---------------------------------------------------
    # CHARTS
    # ---------------------------------------------------

    col1, col2 = st.columns(2)


    # Sales chart

    with col1:

        st.subheader("📊 Sales by Category")

        category_sales = (
            filtered_df
            .groupby("Category")["Sales"]
            .sum()
            .reset_index()
        )

        fig_sales = px.bar(
            category_sales,
            x="Category",
            y="Sales",
            title="Sales Performance"
        )

        fig_sales.update_layout(
            xaxis_title="Category",
            yaxis_title="Sales ($)",
            template="plotly_white"
        )

        st.plotly_chart(
            fig_sales,
            use_container_width=True
        )


    # Profit chart

    with col2:

        st.subheader("💹 Profit by Category")

        category_profit = (
            filtered_df
            .groupby("Category")["Profit"]
            .sum()
            .reset_index()
        )

        fig_profit = px.bar(
            category_profit,
            x="Category",
            y="Profit",
            title="Profit Performance"
        )

        fig_profit.update_layout(
            xaxis_title="Category",
            yaxis_title="Profit ($)",
            template="plotly_white"
        )

        st.plotly_chart(
            fig_profit,
            use_container_width=True
        )


    # ---------------------------------------------------
    # DATA TABLE
    # ---------------------------------------------------

    st.divider()

    st.subheader("📋 Shared Analytics Dataset")

    st.caption(
        f"Showing {len(filtered_df)} records"
    )

    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )


except Exception as e:

    st.error(
        f"Error loading dashboard: {e}"
    )


# ---------------------------------------------------
# ACTIVE ANALYSTS
# ---------------------------------------------------

st.divider()

st.subheader("🟢 Active Analysts")

st.write(
    "Join the shared workspace to collaborate "
    "with other analysts."
)


# ---------------------------------------------------
# ANALYST NAME
# ---------------------------------------------------

analyst_name = st.text_input(
    "👤 Enter your analyst name",
    placeholder="Example: Faraz"
)


# ---------------------------------------------------
# JOIN WORKSPACE
# ---------------------------------------------------

if st.button("🟢 Join Workspace"):

    if analyst_name.strip():

        try:

            register_analyst(
                analyst_name.strip()
            )

            st.success(
                f"Welcome to the workspace, "
                f"{analyst_name.strip()}! 🎉"
            )

            st.rerun()

        except Exception as e:

            st.error(
                f"Unable to join workspace: {e}"
            )

    else:

        st.warning(
            "Please enter your name first."
        )


# ---------------------------------------------------
# DISPLAY ACTIVE ANALYSTS
# ---------------------------------------------------

try:

    # Update current analyst presence first

    if analyst_name.strip():

        update_analyst_presence(
            analyst_name.strip()
        )


    # Get active analysts

    active_analysts = get_active_analysts()


    if active_analysts:

        st.write(
            "👥 Analysts currently active:"
        )


        for analyst in active_analysts:

            st.markdown(
                f"🟢 **{analyst['username']}** — Online"
            )


    else:

        st.info(
            "No analysts are currently active."
        )


except Exception as e:

    st.error(
        f"Unable to load active analysts: {e}"
    )


# ---------------------------------------------------
# COLLABORATION WORKSPACE
# ---------------------------------------------------

st.divider()

st.subheader(
    "👥 Real-Time Collaboration Workspace"
)

st.write(
    "Share insights and discuss your analytics "
    "with other analysts."
)


# ---------------------------------------------------
# NEW MESSAGE
# ---------------------------------------------------

message = st.text_area(
    "💬 Share an Insight",
    placeholder=(
        "Example: Technology has the highest "
        "sales in our dataset."
    )
)


# ---------------------------------------------------
# SHARE INSIGHT
# ---------------------------------------------------

if st.button("🚀 Share Insight"):

    if not analyst_name.strip():

        st.warning(
            "Please enter your analyst name "
            "above before sharing an insight."
        )

    elif not message.strip():

        st.warning(
            "Please enter an insight."
        )

    else:

        try:

            add_message(
                analyst_name.strip(),
                message.strip()
            )

            st.success(
                "✅ Your insight has been shared!"
            )

            st.rerun()

        except Exception as e:

            st.error(
                f"Unable to share insight: {e}"
            )


# ---------------------------------------------------
# DISPLAY SHARED INSIGHTS
# ---------------------------------------------------

st.subheader(
    "💬 Shared Team Insights"
)


try:

    messages = get_messages()


    if messages:

        for item in messages:

            with st.container():

                st.markdown(
                    f"**👤 {item['username']}**"
                )

                st.write(
                    item["message"]
                )

                if item.get("created_at"):

                    st.caption(
                        f"🕒 {item['created_at']}"
                    )

                st.divider()


    else:

        st.info(
            "No insights shared yet. "
            "Be the first analyst to start "
            "the conversation!"
        )


except Exception as e:

    st.error(
        f"Unable to load shared insights: {e}"
    )