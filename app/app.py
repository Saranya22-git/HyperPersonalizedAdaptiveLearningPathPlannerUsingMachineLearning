# =========================================================
# PATH SETUP
# =========================================================
import sys
import os

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(ROOT_DIR)

import sys
import os
from src.interview_questions import get_interview_questions

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(ROOT_DIR)

# =========================================================
# IMPORTS
# =========================================================
import streamlit as st
import pandas as pd
import joblib

from src.role_skill_mapping import get_role_skills
from src.recommendation_engine import recommend_next_topic
from src.project_recommender import recommend_project
from src.resume_guidance import resume_readiness

# =========================================================
# PAGE CONFIG
# =========================================================
st.set_page_config(
    page_title="Hyper-Personalized Adaptive Learning Path Planner",
    layout="centered"
)

# =========================================================
# LOAD DATA & MODELS
# =========================================================
df = pd.read_csv(os.path.join(ROOT_DIR, "data", "raw", "learning_data_final_10000.csv"))

model = joblib.load(os.path.join(ROOT_DIR, "models", "mastery_prediction_model.pkl"))
encoders = joblib.load(os.path.join(ROOT_DIR, "models", "label_encoders.pkl"))

# =========================================================
# TITLE
# =========================================================
st.title("🎓 Hyper-Personalized Adaptive Learning Path Planner")
st.caption("Using Machine Learning")

# =========================================================
# USER PROFILE
# =========================================================
st.header("👤 Learner Profile")

name = st.text_input("Name")
career_goal = st.selectbox("Career Goal", sorted(df["career_goal"].unique()))

st.divider()

# =========================================================
# ROLE SKILL ROADMAP
# =========================================================
st.subheader("🧭 Role Skill Roadmap")

required_skills = get_role_skills(career_goal)
st.write("Required skills for this role:")

for skill in required_skills:
    st.markdown(f"- {skill}")

st.divider()

# =========================================================
# LEARNING INPUT
# =========================================================
st.header("📘 Learning Assessment")

main_topic = st.selectbox("Main Topic", sorted(df["main_topic"].unique()))

sub_topics = df[df["main_topic"] == main_topic]["sub_topic"].unique()
sub_topic = st.selectbox("Sub Topic", sub_topics)

quiz_score = st.slider("Quiz Score", 0, 100, 50)
time_spent = st.slider("Time Spent (minutes)", 10, 180, 60)
attempts = st.selectbox("Number of Attempts", [1, 2, 3])

# =========================================================
# PREDICTION & RECOMMENDATION
# =========================================================
if st.button("🔮 Predict & Recommend"):

    row = df[df["sub_topic"] == sub_topic].iloc[0]

    input_data = pd.DataFrame([{
        "career_goal": encoders["career_goal"].transform([career_goal])[0],
        "main_topic": encoders["main_topic"].transform([main_topic])[0],
        "sub_topic": encoders["sub_topic"].transform([sub_topic])[0],
        "difficulty": encoders["difficulty"].transform([row["difficulty"]])[0],
        "role_skill": encoders["role_skill"].transform([row["role_skill"]])[0],
        "skill_category": encoders["skill_category"].transform([row["skill_category"]])[0],
        "quiz_score": quiz_score,
        "time_spent": time_spent,
        "attempts": attempts,
        "project_level": encoders["project_level"].transform([row["project_level"]])[0],
        "project_name": encoders["project_name"].transform([row["project_name"]])[0],
        "certification": encoders["certification"].transform([row["certification"]])[0]
    }])

    mastery_encoded = model.predict(input_data)[0]
    mastery = encoders["mastery_level"].inverse_transform([mastery_encoded])[0]

    next_topic, explanation = recommend_next_topic(
        df,
        main_topic,
        sub_topic,
        mastery
    )

    project = recommend_project(mastery)
    resume_tip = resume_readiness(mastery)

    # =====================================================
    # RESULTS
    # =====================================================
    st.success(f"Predicted Mastery Level: {mastery}")

    st.subheader("📌 Recommended Next Topic")
    st.write(next_topic)

    st.subheader("🤖 Why this recommendation?")
    st.info(explanation)

    st.subheader("🛠️ Suggested Project")
    st.write(project)

    st.subheader("📄 Resume Guidance")
    st.write(resume_tip)

    st.subheader("🎓 Certification Guidance")
    st.write(row["certification"])
    # =====================================================
    # INTERVIEW QUESTIONS
    # =====================================================
    st.subheader("💼 Interview Questions to Practice")

    questions = get_interview_questions(career_goal, mastery)

    if questions:
        for i, q in enumerate(questions, start=1):
            st.markdown(f"**Q{i}.** {q}")
    else:
        st.write("No interview questions available for this role yet.")
