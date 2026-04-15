# import fitz
# import google.generativeai as genai
# import os
# from dotenv import load_dotenv
# from analyze_pdf import analyze_resume
# def extract_text_from_resume(pdf_path):
#     doc=fitz.open(pdf_path)
#     text=""
#     for page in doc:
#         text=page.get_text()
#     return text
# pdf_path="iitBhubaneswarInternshipApplicationForm.pdf"
# resume_content=extract_text_from_resume(pdf_path)
# jod_description=b_description="""

# """
# result=analyze_resume(resume_content,jod_description)
# print("Resume Analysis:\n")
# print(result)


# import streamlit as st
# import json
# import pandas as pd
# import plotly.express as px

# from analyze_pdf import analyze_resume
# from utils import extract_text_from_pdf

# st.set_page_config(page_title="AI Resume Analyzer", layout="wide")

# st.title("AI Resume Analyzer")
# st.write("Upload your resume and compare it with a job description.")

# uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

# job_description = st.text_area("Paste Job Description")

# if st.button("Analyze Resume"):

#     if uploaded_file and job_description:

#         resume_text = extract_text_from_pdf(uploaded_file)

#         with st.spinner("Analyzing Resume..."):

#             result = analyze_resume(resume_text, job_description)

#             try:
#                 data = json.loads(result)
#             except:
#                 st.error("AI response formatting issue")
#                 st.write(result)
#                 st.stop()

#         score = data["score"]
#         missing_skills = data["missing_skills"]
#         links = data["youtube_links"]
#         suggestions = data["suggestions"]
#         summary = data["summary"]

#         # MATCH SCORE
#         st.subheader("Resume Match Score")

#         st.metric("Score", f"{score}/100")

#         # SKILL GAP VISUALIZATION

#         st.subheader("Skill Gap Visualization")

#         df = pd.DataFrame({
#             "Category":["Matched Skills","Missing Skills"],
#             "Value":[100-len(missing_skills)*5, len(missing_skills)*5]
#         })

#         fig = px.pie(df,
#                      values="Value",
#                      names="Category",
#                      color_discrete_sequence=["green","red"])

#         st.plotly_chart(fig)

#         # MISSING SKILLS

#         st.subheader("Missing Skills")

#         for skill in missing_skills:
#             st.write(f"- {skill}")

#         # LEARNING RESOURCES

#         st.subheader("Recommended Learning Videos")

#         for link in links:
#             st.write(link)

#         # SUGGESTIONS

#         st.subheader("Suggestions")

#         for s in suggestions:
#             st.write(f"- {s}")

#         # SUMMARY

#         st.subheader("Summary")

#         st.write(summary)

#     else:
#         st.warning("Upload resume and enter job description.")


# import streamlit as st
# import json
# import pandas as pd
# import plotly.express as px
# import plotly.graph_objects as go
# import re

# from analyze_pdf import analyze_resume
# from utils import extract_text_from_pdf

# st.set_page_config(page_title="AI Resume Analyzer", layout="wide")

# st.title("AI Resume Analyzer")
# st.write("Upload your resume and compare it with a job description.")

# # Upload resume
# uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

# # Job description input
# job_description = st.text_area("Paste Job Description")


# if st.button("Analyze Resume"):

#     if uploaded_file and job_description:

#         resume_text = extract_text_from_pdf(uploaded_file)

#         # Loading spinner
#         with st.spinner("Analyzing Resume..."):
#             result = analyze_resume(resume_text, job_description)

#         # Clean AI output (remove ```json blocks if present)
#         cleaned = re.sub(r"```json|```", "", result).strip()

#         # Convert JSON string → Python dictionary
#         try:
#             data = json.loads(cleaned)
#         except:
#             st.error("AI returned invalid JSON")
#             st.write(cleaned)
#             st.stop()

#         score = data["score"]
#         missing_skills = data["missing_skills"]
#         links = data["youtube_links"]
#         suggestions = data["suggestions"]
#         summary = data["summary"]

#         # -------------------------
#         # ATS SCORE GAUGE
#         # -------------------------

#         st.subheader("ATS Resume Match Score")

#         fig = go.Figure(go.Indicator(
#             mode="gauge+number",
#             value=score,
#             title={'text': "Match Score"},
#             gauge={
#                 'axis': {'range': [0, 100]},
#                 'bar': {'color': "green"},
#                 'steps': [
#                     {'range': [0, 40], 'color': "red"},
#                     {'range': [40, 70], 'color': "orange"},
#                     {'range': [70, 100], 'color': "green"}
#                 ]
#             }
#         ))

#         st.plotly_chart(fig, use_container_width=True)

#         # -------------------------
#         # SKILL GAP VISUALIZATION
#         # -------------------------

#         st.subheader("Skill Gap Visualization")

#         total_skills = len(missing_skills) + 5
#         matched_skills = total_skills - len(missing_skills)

#         df = pd.DataFrame({
#             "Category": ["Matched Skills", "Missing Skills"],
#             "Value": [matched_skills, len(missing_skills)]
#         })

#         fig = px.pie(
#             df,
#             values="Value",
#             names="Category",
#             hole=0.5,
#             color="Category",
#             color_discrete_map={
#                 "Matched Skills": "green",
#                 "Missing Skills": "red"
#             }
#         )

#         st.plotly_chart(fig, use_container_width=True)

#         # -------------------------
#         # MISSING SKILLS
#         # -------------------------

#         st.subheader("Missing Skills")

#         if missing_skills:
#             for skill in missing_skills:
#                 st.write(f"- {skill}")
#         else:
#             st.success("No major skills missing 🎉")

#         # -------------------------
#         # LEARNING RESOURCES
#         # -------------------------

#         st.subheader("Recommended Learning Videos")

#         for link in links:
#             st.write(link)

#         # -------------------------
#         # SUGGESTIONS
#         # -------------------------

#         st.subheader("Suggestions")

#         for suggestion in suggestions:
#             st.write(f"- {suggestion}")

#         # -------------------------
#         # SUMMARY
#         # -------------------------

#         st.subheader("Summary")

#         st.write(summary)

#     else:
#         st.warning("Please upload a resume and enter the job description.")


# import streamlit as st
# import json
# import pandas as pd
# import plotly.express as px
# import plotly.graph_objects as go
# import re

# from analyze_pdf import analyze_resume
# from utils import extract_text_from_pdf

# st.set_page_config(page_title="AI Resume Analyzer", layout="wide")

# st.title("AI Resume Analyzer")
# st.write("Upload your resume and compare it with a job description.")

# uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

# job_description = st.text_area("Paste Job Description")


# if st.button("Analyze Resume"):

#     if uploaded_file and job_description:

#         resume_text = extract_text_from_pdf(uploaded_file)

#         with st.spinner("Analyzing Resume..."):
#             result = analyze_resume(resume_text, job_description)

#         # Clean AI output
#         cleaned = re.sub(r"```json|```", "", result).strip()

#         try:
#             data = json.loads(cleaned)
#         except:
#             st.error("AI returned invalid JSON")
#             st.write(cleaned)
#             st.stop()

#         score = data["score"]
#         missing_skills = data["missing_skills"]
#         resume_additions = data["resume_additions"]
#         suggestions = data["suggestions"]
#         summary = data["summary"]

#         # -------------------------
#         # ATS SCORE GAUGE
#         # -------------------------

#         st.subheader("ATS Resume Match Score")

#         fig = go.Figure(go.Indicator(
#             mode="gauge+number",
#             value=score,
#             title={'text': "Match Score"},
#             gauge={
#                 'axis': {'range': [0, 100]},
#                 'bar': {'color': "green"},
#                 'steps': [
#                     {'range': [0, 40], 'color': "red"},
#                     {'range': [40, 70], 'color': "orange"},
#                     {'range': [70, 100], 'color': "green"}
#                 ]
#             }
#         ))

#         st.plotly_chart(fig, use_container_width=True)

#         # -------------------------
#         # SKILL GAP VISUALIZATION
#         # -------------------------

#         st.subheader("Skill Gap Visualization")

#         total_skills = len(missing_skills) + 5
#         matched_skills = total_skills - len(missing_skills)

#         df = pd.DataFrame({
#             "Category": ["Matched Skills", "Missing Skills"],
#             "Value": [matched_skills, len(missing_skills)]
#         })

#         fig = px.pie(
#             df,
#             values="Value",
#             names="Category",
#             hole=0.5,
#             color="Category",
#             color_discrete_map={
#                 "Matched Skills": "green",
#                 "Missing Skills": "red"
#             }
#         )

#         st.plotly_chart(fig, use_container_width=True)

#         # -------------------------
#         # MISSING SKILLS
#         # -------------------------

#         st.subheader("Missing Skills")

#         if missing_skills:
#             for skill in missing_skills:
#                 st.write(f"- {skill}")
#         else:
#             st.success("No major skills missing 🎉")

#         # -------------------------
#         # WHAT TO ADD IN RESUME
#         # -------------------------

#         st.subheader("What to Add in Resume After Learning The Missing Skills")
        
#         for skill, text in resume_additions.items():

#             st.markdown(f"**{skill}**")
#             st.write(text)
#             st.write("")

#         # -------------------------
#         # SUGGESTIONS
#         # -------------------------

#         st.subheader("Suggestions to Improve Resume")

#         for suggestion in suggestions:
#             st.write(f"- {suggestion}")

#         # -------------------------
#         # SUMMARY
#         # -------------------------

#         st.subheader("Summary")

#         st.write(summary)

#     else:
#         st.warning("Please upload a resume and enter the job description.")


import streamlit as st
import json
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import re

from analyze_pdf import analyze_resume
from utils import extract_text_from_pdf

st.set_page_config(page_title="AI Resume Analyzer", layout="wide")

st.title("Resume Analyzer of SeekhoOne")
st.write("Upload your resume and compare it with a job description.")

uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
job_description = st.text_area("Paste Job Description")

if st.button("Analyze Resume"):

    if uploaded_file and job_description:

        resume_text = extract_text_from_pdf(uploaded_file)

        with st.spinner("Analyzing Resume..."):
            result = analyze_resume(resume_text, job_description)

        cleaned = re.sub(r"```json|```", "", result).strip()

        try:
            data = json.loads(cleaned)
        except:
            st.error("AI returned invalid JSON")
            st.write(cleaned)
            st.stop()
        

        score = data["score"]
        missing_skills = data["missing_skills"]
        missing_keywords = data["missing_keywords"]
        resume_additions = data["resume_additions"]
        bullets = data["generated_resume_bullets"]
        suggestions = data["suggestions"]
        summary = data["summary"]

        # ----------------------
        # ATS SCORE GAUGE
        # ----------------------

        st.subheader("ATS Resume Match Score")

        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=score,
            title={'text': "ATS Score"},
            gauge={
                'axis': {'range': [0, 100]},
                'bar': {'color': "green"},
                'steps': [
                    {'range': [0, 40], 'color': "red"},
                    {'range': [40, 70], 'color': "orange"},
                    {'range': [70, 100], 'color': "green"}
                ]
            }
        ))

        st.plotly_chart(fig, use_container_width=True)

        # ----------------------
        # SKILL GAP DONUT CHART
        # ----------------------

        st.subheader("Skill Gap Visualization")

        total_skills = len(missing_skills) + 5
        matched = total_skills - len(missing_skills)

        df = pd.DataFrame({
            "Category": ["Matched Skills", "Missing Skills"],
            "Value": [matched, len(missing_skills)]
        })

        fig = px.pie(
            df,
            values="Value",
            names="Category",
            hole=0.5,
            color="Category",
            color_discrete_map={
                "Matched Skills": "green",
                "Missing Skills": "red"
            }
        )

        st.plotly_chart(fig)

        # ----------------------
        # SKILL RADAR GRAPH
        # ----------------------

        st.subheader("Skill Radar Analysis")

        skills = missing_skills[:5]

        radar_df = pd.DataFrame({
            "Skill": skills,
            "Knowledge Gap": [5]*len(skills)
        })

        fig = px.line_polar(
            radar_df,
            r="Knowledge Gap",
            theta="Skill",
            line_close=True
        )

        fig.update_traces(fill='toself')

        st.plotly_chart(fig)

        # ----------------------
        # MISSING SKILLS
        # ----------------------

        st.subheader("Missing Skills")

        for skill in missing_skills:
            st.write(f"- {skill}")

        # ----------------------
        # ATS KEYWORD SCANNER
        # ----------------------

        st.subheader("Missing ATS Keywords")

        for keyword in missing_keywords:
            st.write(f"- {keyword}")

        # ----------------------
        # WHAT TO ADD IN RESUME
        # ----------------------

        st.subheader("What To Add In Resume After Learning")

        for skill, text in resume_additions.items():

            st.markdown(f"**{skill}**")
            st.write(text)

        # ----------------------
        # AI BULLET GENERATOR
        # ----------------------

        st.subheader("AI Generated Resume Bullet Points")

        for bullet in bullets:
            st.write(f"• {bullet}")

        # ----------------------
        # SUGGESTIONS
        # ----------------------

        st.subheader("Suggestions")

        for suggestion in suggestions:
            st.write(f"- {suggestion}")

        # ----------------------
        # SUMMARY
        # ----------------------

        st.subheader("Summary")

        st.write(summary)

    else:
        st.warning("Upload resume and enter job description.")


# import streamlit as st
# import json
# import pandas as pd
# import plotly.express as px
# import plotly.graph_objects as go
# import re

# from analyze_pdf import analyze_resume
# from utils import extract_text_from_pdf

# st.set_page_config(page_title="AI Resume Analyzer", layout="wide")

# st.title("AI Resume Analyzer")
# st.write("Upload your resume and compare it with a job description.")

# uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])
# job_description = st.text_area("Paste Job Description")


# if st.button("Analyze Resume"):

#     if uploaded_file and job_description:

#         resume_text = extract_text_from_pdf(uploaded_file)

#         with st.spinner("Analyzing Resume..."):
#             result = analyze_resume(resume_text, job_description)

#         # -------------------------
#         # CLEAN AI RESPONSE
#         # -------------------------

#         cleaned = re.sub(r"```json|```", "", result).strip()

#         json_match = re.search(r"\{.*\}", cleaned, re.DOTALL)

#         if json_match:

#             json_string = json_match.group()

#             try:
#                 data = json.loads(json_string)
#             except json.JSONDecodeError:
#                 st.error("JSON parsing failed")
#                 st.write(json_string)
#                 st.stop()

#         else:
#             st.error("No JSON found in AI response")
#             st.write(cleaned)
#             st.stop()

#         # -------------------------
#         # EXTRACT DATA
#         # -------------------------

#         score = data["score"]
#         missing_skills = data["missing_skills"]
#         missing_keywords = data["missing_keywords"]
#         resume_additions = data["resume_additions"]
#         bullets = data["generated_resume_bullets"]
#         rewritten_resume = data["ats_rewritten_resume"]
#         suggestions = data["suggestions"]
#         summary = data["summary"]

#         # -------------------------
#         # ATS SCORE GAUGE
#         # -------------------------

#         st.subheader("ATS Resume Match Score")

#         fig = go.Figure(go.Indicator(
#             mode="gauge+number",
#             value=score,
#             title={'text': "ATS Score"},
#             gauge={
#                 'axis': {'range': [0, 100]},
#                 'bar': {'color': "green"},
#                 'steps': [
#                     {'range': [0, 40], 'color': "red"},
#                     {'range': [40, 70], 'color': "orange"},
#                     {'range': [70, 100], 'color': "green"}
#                 ]
#             }
#         ))

#         st.plotly_chart(fig, use_container_width=True)

#         # -------------------------
#         # SKILL GAP DONUT CHART
#         # -------------------------

#         st.subheader("Skill Gap Visualization")

#         total_skills = len(missing_skills) + 5
#         matched = total_skills - len(missing_skills)

#         df = pd.DataFrame({
#             "Category": ["Matched Skills", "Missing Skills"],
#             "Value": [matched, len(missing_skills)]
#         })

#         fig = px.pie(
#             df,
#             values="Value",
#             names="Category",
#             hole=0.5,
#             color="Category",
#             color_discrete_map={
#                 "Matched Skills": "green",
#                 "Missing Skills": "red"
#             }
#         )

#         st.plotly_chart(fig)

#         # -------------------------
#         # SKILL RADAR CHART
#         # -------------------------

#         if len(missing_skills) > 0:

#             st.subheader("Skill Radar Analysis")

#             radar_df = pd.DataFrame({
#                 "Skill": missing_skills[:6],
#                 "Gap Level": [5]*len(missing_skills[:6])
#             })

#             fig = px.line_polar(
#                 radar_df,
#                 r="Gap Level",
#                 theta="Skill",
#                 line_close=True
#             )

#             fig.update_traces(fill='toself')

#             st.plotly_chart(fig)

#         # -------------------------
#         # MISSING SKILLS
#         # -------------------------

#         st.subheader("Missing Skills")

#         if missing_skills:
#             for skill in missing_skills:
#                 st.write(f"- {skill}")
#         else:
#             st.success("No major skills missing 🎉")

#         # -------------------------
#         # ATS KEYWORD SCANNER
#         # -------------------------

#         st.subheader("Missing ATS Keywords")

#         if missing_keywords:
#             for keyword in missing_keywords:
#                 st.write(f"- {keyword}")
#         else:
#             st.success("No important keywords missing")

#         # -------------------------
#         # WHAT TO ADD IN RESUME
#         # -------------------------

#         st.subheader("What To Add In Resume After Learning")

#         if resume_additions:
#             for skill, text in resume_additions.items():
#                 st.markdown(f"**{skill}**")
#                 st.write(text)

#         # -------------------------
#         # AI BULLET GENERATOR
#         # -------------------------

#         st.subheader("AI Generated Resume Bullet Points")

#         for bullet in bullets:
#             st.write(f"• {bullet}")

#         # -------------------------
#         # ATS REWRITTEN RESUME
#         # -------------------------

#         st.subheader("ATS Optimized Resume")

#         st.code(rewritten_resume)

#         # -------------------------
#         # SUGGESTIONS
#         # -------------------------

#         st.subheader("Suggestions")

#         for suggestion in suggestions:
#             st.write(f"- {suggestion}")

#         # -------------------------
#         # SUMMARY
#         # -------------------------

#         st.subheader("Summary")

#         st.write(summary)

#     else:
#         st.warning("Please upload a resume and enter the job description.")

