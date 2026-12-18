
import streamlit as st
import pandas as pd
import numpy as np
import joblib
import json

st.set_page_config(
    page_title="SocialPulse AI",
    page_icon="📈",
    layout="wide"
)

@st.cache_resource
def load_model():

    model = joblib.load(
        "artifacts/socialpulse_model.joblib"
    )

    with open(
        "artifacts/model_metadata.json"
    ) as f:

        metadata = json.load(f)

    return model, metadata


model, metadata = load_model()

st.title("📈 SocialPulse AI")

st.subheader(
    "Intelligent Social Media Trend Prediction"
)

st.markdown(
    """
    Analyse historical engagement patterns and estimate
    whether a video is likely to experience unusually
    high view growth over the following 24 hours.
    """
)

st.info(
    "This is a historical-data-based prediction tool. "
    "It does not connect to live YouTube data."
)

st.divider()

st.header("1. Current engagement")

col1, col2 = st.columns(2)

with col1:

    views = st.number_input(
        "Current views",
        min_value=1,
        value=100000
    )

    likes = st.number_input(
        "Current likes",
        min_value=0,
        value=5000
    )

    comments = st.number_input(
        "Current comments",
        min_value=0,
        value=500
    )

    dislikes = st.number_input(
        "Current dislikes",
        min_value=0,
        value=100
    )

with col2:

    age = st.number_input(
        "Hours since first observation",
        min_value=0.0,
        value=24.0
    )

    hour = st.slider(
        "Current hour (UTC)",
        0, 23, 12
    )

    day = st.selectbox(
        "Day of week",
        options=list(range(7)),
        format_func=lambda x: [
            "Monday", "Tuesday", "Wednesday",
            "Thursday", "Friday", "Saturday",
            "Sunday"
        ][x]
    )

st.divider()

st.header("2. Historical engagement")

col3, col4 = st.columns(2)

with col3:

    views_1h = st.number_input(
        "Views approximately 1 hour ago",
        min_value=0,
        value=95000
    )

    likes_1h = st.number_input(
        "Likes approximately 1 hour ago",
        min_value=0,
        value=4700
    )

    comments_1h = st.number_input(
        "Comments approximately 1 hour ago",
        min_value=0,
        value=450
    )

with col4:

    views_6h = st.number_input(
        "Views approximately 6 hours ago",
        min_value=0,
        value=80000
    )

    likes_6h = st.number_input(
        "Likes approximately 6 hours ago",
        min_value=0,
        value=4000
    )

    comments_6h = st.number_input(
        "Comments approximately 6 hours ago",
        min_value=0,
        value=350
    )


if st.button(
    "Predict Trend Momentum",
    type="primary"
):

    if (
        views_1h > views or
        views_6h > views or
        likes_1h > likes or
        likes_6h > likes or
        comments_1h > comments or
        comments_6h > comments
    ):

        st.error(
            "Historical engagement cannot exceed "
            "current engagement in this example."
        )

    else:

        features = {

            "log_views": np.log1p(views),

            "log_likes": np.log1p(likes),

            "log_comments": np.log1p(comments),

            "log_dislikes": np.log1p(dislikes),

            "like_rate": likes / views,

            "comment_rate": comments / views,

            "dislike_rate": dislikes / views,

            "h1_view_growth": (
                np.log1p(views) -
                np.log1p(views_1h)
            ),

            "h1_like_growth": (
                np.log1p(likes) -
                np.log1p(likes_1h)
            ),

            "h1_comment_growth": (
                np.log1p(comments) -
                np.log1p(comments_1h)
            ),

            "h6_view_growth": (
                np.log1p(views) -
                np.log1p(views_6h)
            ),

            "h6_like_growth": (
                np.log1p(likes) -
                np.log1p(likes_6h)
            ),

            "h6_comment_growth": (
                np.log1p(comments) -
                np.log1p(comments_6h)
            ),

            "h1_history_available": 1,

            "h6_history_available": 1,

            "video_age_hours": age,

            "hour": hour,

            "day_of_week": day,

            "is_weekend": int(day >= 5)
        }

        input_df = pd.DataFrame(
            [features]
        )[metadata["features"]]

        probability = model.predict_proba(
            input_df
        )[0, 1]

        threshold = metadata[
            "classification_threshold"
        ]

        prediction = int(
            probability >= threshold
        )

        st.divider()

        st.header("3. Prediction results")

        col5, col6 = st.columns(2)

        with col5:

            st.metric(
                "High-growth probability",
                f"{probability * 100:.2f}%"
            )

        with col6:

            st.metric(
                "Decision threshold",
                f"{threshold * 100:.2f}%"
            )

        if prediction == 1:

            st.success(
                "HIGH TREND MOMENTUM: The model "
                "classifies this video as likely to "
                "experience high view growth."
            )

        else:

            st.warning(
                "LOWER TREND MOMENTUM: The model "
                "does not classify this video as "
                "high-growth at the selected threshold."
            )

        st.caption(
            "The probability is a model estimate, "
            "not a guarantee of future performance. "
            "It should not be interpreted as a calibrated "
            "real-world probability unless calibration "
            "has been independently tested."
        )

        st.subheader("Input engagement indicators")

        st.dataframe(
            input_df,
            use_container_width=True
        )

st.divider()

st.caption(
    "SocialPulse AI | M516 Business Project in Big Data and AI"
)
