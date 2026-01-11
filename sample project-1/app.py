import streamlit as st
import os
from resume_parser import parse_resume
from skill_extractor import SkillExtractor
from matcher import get_matched_skills, get_missing_skills
from scorer import calculate_match_score

# Initialize Skill Extractor
SKILLS_CSV = "data/skills.csv"
extractor = SkillExtractor(SKILLS_CSV)

st.set_page_config(page_title="Pro AI Resume Analyzer", page_icon="🚀", layout="wide")

st.title("🚀 Pro AI Resume Analyzer")
st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    st.subheader("📁 Upload Resume")
    uploaded_file = st.file_uploader("Upload PDF or DOCX", type=["pdf", "docx"])

with col2:
    st.subheader("📝 Job Description")
    jd_text = st.text_area("Paste the job description here", height=200)

if st.button("Analyze Match"):
    if uploaded_file and jd_text:
        with st.spinner("Processing..."):
            try:
                # 1. Parse Resume
                resume_text = parse_resume(uploaded_file)
                
                # 2. Extract Skills
                resume_skills = extractor.extract_skills(resume_text)
                jd_skills = extractor.extract_skills(jd_text)
                
                # 3. Match and Score
                score = calculate_match_score(resume_skills, jd_skills)
                matched = get_matched_skills(resume_skills, jd_skills)
                missing = get_missing_skills(resume_skills, jd_skills)
                
                # --- Display Results ---
                st.header("📊 Analysis Results")
                
                # Score Metric
                st.metric(label="Match Score", value=f"{score}%")
                
                if score >= 75:
                    st.success("Strong Match! Your profile matches most requirements.")
                elif score >= 50:
                    st.warning("Moderate Match. Consider highlighting more skills.")
                else:
                    st.error("Low Match. You might need to bridge the skill gap.")

                res_col1, res_col2 = st.columns(2)
                
                with res_col1:
                    st.subheader("✅ Matched Skills")
                    if matched:
                        st.write(", ".join(matched))
                    else:
                        st.write("No matching skills found.")
                
                with res_col2:
                    st.subheader("❌ Missing Skills")
                    if missing:
                        st.write(", ".join(missing))
                    else:
                        st.write("No missing skills! (Based on our library)")
                
                st.divider()
                with st.expander("Detected Resume Skills"):
                    st.write(", ".join(resume_skills) if resume_skills else "None detected.")
                    
            except Exception as e:
                st.error(f"Error: {e}")
    else:
        st.info("Please upload a resume and provide a job description.")

st.sidebar.markdown("### How it works")
st.sidebar.write("1. **Parsing**: Extracts text from your resume.")
st.sidebar.write("2. **Extraction**: Uses NLP to identify technical skills.")
st.sidebar.write("3. **Scoring**: Compares your skills against the job description.")
