import streamlit as st
import pandas as pd
import numpy as np

# ---------------------------
# PAGE CONFIG
# ---------------------------
st.set_page_config(page_title="AI Career Decision Platform", layout="wide")

st.title("🎓 AI Platform: University to Labor Market Alignment")
st.markdown("### Smart Decision Support System for Employability")

# ---------------------------
# SKILLS (FROM CURRICULUM)
# ---------------------------
skills = [
    "Python", "Data Analysis", "Excel", "ERP",
    "FinTech", "Cybersecurity", "AI", "English", "Entrepreneurship"
]

# ---------------------------
# STUDENTS DATA (10 students)
# ---------------------------
students = pd.DataFrame({
    "Name": ["Ali Guasmi", "Sara Hamidi", "Yacine Dris", "Lina Abdmoumen", "Omar Slimani", "Nadia Fodili", "Karim Elhadj", "Amina Mahdaoui", "Bilal Chawat", "Sofia ben salah"],
    "Major": [
        "Quantitative Economics", "Finance", "Marketing", "Digital Economy",
        "Accounting", "HR", "Finance", "Marketing", "Economics", "Digital Economy"
    ],
    "Python": [1, 0, 0, 1, 0, 0, 0, 0, 0, 1],
    "Data Analysis": [1, 0, 0, 1, 0, 0, 1, 0, 0, 1],
    "Excel": [1, 1, 1, 1, 1, 1, 1, 1, 0, 1],
    "ERP": [0, 1, 0, 0, 1, 0, 1, 0, 0, 0],
    "FinTech": [0, 1, 0, 1, 0, 0, 1, 0, 0, 1],
    "Cybersecurity": [0, 0, 0, 1, 0, 0, 0, 0, 0, 1],
    "AI": [1, 0, 0, 1, 0, 0, 0, 0, 0, 1],
    "English": [0, 1, 1, 0, 0, 0, 1, 0, 0, 1],
    "Entrepreneurship": [1, 1, 1, 1, 1, 1, 1, 1, 0, 1]
})

# ---------------------------
# JOB MARKET
# ---------------------------
jobs = pd.DataFrame({
    "Job": ["Data Analyst", "Financial Analyst", "Digital Marketer", "Accountant", "ERP Specialist"],
    "Python": [1, 0, 0, 0, 0],
    "Data Analysis": [1, 1, 0, 0, 0],
    "Excel": [1, 1, 1, 1, 1],
    "ERP": [0, 1, 0, 1, 1],
    "FinTech": [0, 1, 0, 0, 0],
    "Cybersecurity": [0, 0, 0, 0, 1],
    "AI": [1, 0, 0, 0, 0],
    "English": [1, 1, 1, 1, 1],
    "Entrepreneurship": [0, 0, 1, 0, 0]
})

# ---------------------------
# SELECT STUDENT
# ---------------------------
student_name = st.selectbox("👤 Select Student", students["Name"])
student = students[students["Name"] == student_name].iloc[0]

# ---------------------------
# STUDENT INFO
# ---------------------------
st.subheader("🎓 Student Profile")
col1, col2 = st.columns(2)

col1.metric("Name", student["Name"])
col2.metric("Major", student["Major"])

# ---------------------------
# SKILLS DASHBOARD
# ---------------------------
st.subheader("📊 Skills Overview")

cols = st.columns(3)

for i, s in enumerate(skills):
    cols[i % 3].metric(label=s, value=student[s])

# ---------------------------
# JOB MATCHING
# ---------------------------
st.subheader("💼 Job Matching Analysis")

results = []

for i, job in jobs.iterrows():
    score = 0
    missing = []

    for skill in skills:
        if student[skill] >= job[skill]:
            score += 1
        else:
            missing.append(skill)

    match_percentage = round(score / len(skills) * 100, 2)

    results.append({
        "Job": job["Job"],
        "Match": match_percentage,
        "Missing": missing
    })

# ---------------------------
# DISPLAY RESULTS
# ---------------------------
for r in results:
    st.markdown(f"### 📌 {r['Job']}")
    
    col1, col2 = st.columns(2)
    
    col1.metric("Match Score", f"{r['Match']}%")
    
    if r["Missing"]:
        col2.warning("Missing Skills")
        for m in r["Missing"]:
            col2.write(f"- {m}")
    else:
        col2.success("Fully Qualified")

# ---------------------------
# EMPLOYABILITY SCORE
# ---------------------------
st.subheader("🎯 Employability Score")

english_weight = 0.3
skill_score = np.mean([student[s] for s in skills])

employability = round((skill_score * 0.7 + student["English"] * english_weight) * 100, 2)

st.metric("Score", f"{employability}%")

# ---------------------------
# DECISION SYSTEM
# ---------------------------
st.subheader("🧠 Career Decision Recommendation")

if employability >= 70:
    st.success("✅ Strong Employability: Ready for Job Market")

elif employability >= 50:
    st.warning("⚠️ Average: Needs to improve skills before employment")
    st.write("📌 Recommendation: Upskill in missing areas")

else:
    st.error("❌ Low Employability: Not ready for job market")
    st.write("🎓 Recommendation: Redirect to Vocational Training Programs")
    st.write("Examples:")
    st.write("- Practical accounting training")
    st.write("- Digital marketing bootcamp")
    st.write("- Technical ERP training")

# ---------------------------
# STUDENT RECOMMENDATIONS
# ---------------------------
st.subheader("💡 Student Recommendations")

missing_all = set()

for r in results:
    for m in r["Missing"]:
        missing_all.add(m)

if missing_all:
    for m in missing_all:
        st.write(f"- Improve {m}")

# ---------------------------
# UNIVERSITY RECOMMENDATIONS
# ---------------------------
st.subheader("🏫 University Policy Recommendations")

if "English" in missing_all:
    st.write("📌 Strengthen English courses (Common Core)")

if "Python" in missing_all or "AI" in missing_all:
    st.write("📌 Integrate AI and Data Science into all programs")

if "ERP" in missing_all:
    st.write("📌 Introduce ERP systems training (SAP, Odoo)")

if "FinTech" in missing_all:
    st.write("📌 Expand FinTech specialization")

st.success("🚀 AI System supports academic and strategic decision-making")
# streamlit run Conferene2_AI_UnivAlger3.py