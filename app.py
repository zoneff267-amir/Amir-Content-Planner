
import streamlit as st
import json
import os
from datetime import date

# -------------------------------
# APP CONFIGURATION
# -------------------------------

st.set_page_config(
    page_title="Coding_World Content Planner",
    page_icon="🎬",
    layout="wide"
)

DATA_FILE = "videos.json"

# -------------------------------
# CUSTOM CSS
# -------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #f8f8f8;
}

.main-title {
    color: #ff0000;
    font-size: 35px;
    font-weight: bold;
}

.subtitle {
    color: #555555;
    font-size: 16px;
}

div.stButton > button {
    background-color: #ff0000;
    color: white;
    border-radius: 8px;
    border: none;
    font-weight: bold;
}

div.stButton > button:hover {
    background-color: #cc0000;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# -------------------------------
# DATA MANAGEMENT
# -------------------------------

def load_videos():

    if os.path.exists(DATA_FILE):

        try:
            with open(DATA_FILE, "r") as file:
                return json.load(file)

        except (json.JSONDecodeError, OSError):
            return []

    return []


def save_videos(videos):

    with open(DATA_FILE, "w") as file:
        json.dump(videos, file, indent=4)


if "videos" not in st.session_state:
    st.session_state.videos = load_videos()


# -------------------------------
# HEADER
# -------------------------------

st.markdown(
    '<div class="main-title">🎬 Coding_World</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">YouTube Content Planner Dashboard</div>',
    unsafe_allow_html=True
)

st.divider()


# -------------------------------
# SIDEBAR
# -------------------------------

st.sidebar.title("🎬 Content Planner")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Add Video",
        "All Videos",
        "Content Calendar"
    ]
)


# -------------------------------
# DASHBOARD
# -------------------------------

if page == "Dashboard":

    st.title("📊 Dashboard")

    videos = st.session_state.videos

    total = len(videos)

    shorts = len([
        v for v in videos
        if v["type"] == "Shorts"
    ])

    long_videos = len([
        v for v in videos
        if v["type"] == "Long Video"
    ])

    completed = len([
        v for v in videos
        if v["status"] == "Published"
    ])

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Videos", total)
    col2.metric("Shorts", shorts)
    col3.metric("Long Videos", long_videos)
    col4.metric("Published", completed)

    st.divider()

    st.subheader("📌 Recent Videos")

    if videos:

        for video in reversed(videos[-5:]):

            with st.container(border=True):

                st.subheader(video["title"])

                st.write("Type:", video["type"])
                st.write("Category:", video["category"])
                st.write("Upload Date:", video["date"])
                st.write("Status:", video["status"])

    else:
        st.info("Abhi koi video add nahi kiya gaya hai.")


# -------------------------------
# ADD VIDEO
# -------------------------------

elif page == "Add Video":

    st.title("➕ Add New Video")

    with st.form("video_form"):

        title = st.text_input(
            "Video Title",
            placeholder="Enter your video title"
        )

        video_type = st.selectbox(
            "Video Type",
            ["Shorts", "Long Video"]
        )

        category = st.selectbox(
            "Category",
            [
                "Python",
                "HTML",
                "CSS",
                "JavaScript",
                "AI",
                "Other"
            ]
        )

        description = st.text_area(
            "Video Description"
        )

        upload_date = st.date_input(
            "Upload Date",
            value=date.today()
        )

        status = st.selectbox(
            "Video Status",
            [
                "Idea",
                "Script Ready",
                "Recording",
                "Editing",
                "Scheduled",
                "Published"
            ]
        )

        submit = st.form_submit_button(
            "Save Video"
        )

        if submit:

            if title.strip():

                new_video = {
                    "id": len(st.session_state.videos) + 1,
                    "title": title.strip(),
                    "type": video_type,
                    "category": category,
                    "description": description,
                    "date": str(upload_date),
                    "status": status
                }

                st.session_state.videos.append(new_video)

                save_videos(st.session_state.videos)

                st.success("Video successfully added! 🎉")

            else:

                st.error("Please enter video title.")


# -------------------------------
# ALL VIDEOS
# -------------------------------

elif page == "All Videos":

    st.title("📚 All Videos")

    videos = st.session_state.videos

    search = st.text_input(
        "🔍 Search Video",
        placeholder="Search by title..."
    )

    filter_type = st.selectbox(
        "Filter by Type",
        ["All", "Shorts", "Long Video"]
    )

    filtered_videos = videos

    if search:

        filtered_videos = [
            v for v in filtered_videos
            if search.lower() in v["title"].lower()
        ]

    if filter_type != "All":

        filtered_videos = [
            v for v in filtered_videos
            if v["type"] == filter_type
        ]

    if filtered_videos:

        for video in filtered_videos:

            with st.container(border=True):

                st.subheader(video["title"])

                st.write("Type:", video["type"])
                st.write("Category:", video["category"])
                st.write("Description:", video["description"])
                st.write("Upload Date:", video["date"])
                st.write("Status:", video["status"])

                if st.button(
                    "Delete Video",
                    key=f"delete_{video['id']}"
                ):

                    st.session_state.videos.remove(video)

                    save_videos(st.session_state.videos)

                    st.rerun()

    else:

        st.info("No videos found.")


# -------------------------------
# CONTENT CALENDAR
# -------------------------------

elif page == "Content Calendar":

    st.title("📅 Content Calendar")

    videos = st.session_state.videos

    selected_date = st.date_input(
        "Select Date",
        value=date.today()
    )

    selected_videos = [
        v for v in videos
        if v["date"] == str(selected_date)
    ]

    if selected_videos:

        for video in selected_videos:

            with st.container(border=True):

                st.subheader(video["title"])

                st.write("Type:", video["type"])
                st.write("Status:", video["status"])

    else:

        st.info("Is date par koi video planned nahi hai.")

st.divider()

st.caption("© 2026 Coding_World | YouTube Content Planner")
