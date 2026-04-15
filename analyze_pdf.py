# import google.generativeai as genai 
# from dotenv import load_dotenv
# import os
# from langchain_groq import ChatGroq
# load_dotenv()
# # api_key=os.getenv("GEMINI_API_KEY")
# api_key=os.getenv("GROQ_API_KEY")
# # genai.configure(api_key=api_key)
# configuration={
#     "temparature":1,
#     "top_p":0.95,
#     "top_k":40,
#     "max_output_tokens":8192,
#     "response_mime_type":"text/plain",
# }
# # model=genai.GenerativeModel(
# #     model_name="",
# #     generation_config=configuration
# # )
# model="llama-3.3-70b-versatile"
# groq_chat=ChatGroq(
#     groq_api_key=os.getenv("GROQ_API_KEY"),
#     model_name=model,
# )
# def analyze_resume(resume_content,job_description):
#     prompt=f"""
#     You will act as a professional resume analyzer.
#     Resume:{resume_content}
#     Job_Description:{job_description}
#     Task:
#     -Analyze the resume against the job description.
#     -Give a match score out of 100.
#     -Highlight missing skills or experience .
#     -Suggest Improvements.
#     -If there is any course requirement for any paticular knowledge 
#     then search through the internet with giving youtube video links containing that knowledge .

#     Return the result in structured format:
#     Matching Score : /100
#     Missing Skills : 
#     Youtube Video Link For Getting the Required Knowledge :
#     Suggestions :
#     Summary : 
#     """
#     response=model.generate_content(prompt)
#     return response.text


# import os
# from dotenv import load_dotenv
# from langchain_groq import ChatGroq

# load_dotenv()

# groq_chat = ChatGroq(
#     groq_api_key=os.getenv("GROQ_API_KEY"),
#     model_name="llama-3.3-70b-versatile",
#     temperature=0.5
# )

# def analyze_resume(resume_content, job_description):

#     prompt=f"""
# You are an AI resume analyzer.

# Resume:
# {resume_content}

# Job Description:
# {job_description}

# Return response in JSON format:

# {{
# "score": number,
# "missing_skills": [],
# "youtube_links": [],
# "suggestions": [],
# "summary": ""
# }}
# """

#     response = groq_chat.invoke(prompt)

#     return response.content


# import os
# from dotenv import load_dotenv
# from langchain_groq import ChatGroq

# load_dotenv()

# groq_chat = ChatGroq(
#     groq_api_key=os.getenv("GROQ_API_KEY"),
#     model_name="llama-3.3-70b-versatile",
#     temperature=0.3
# )

# def analyze_resume(resume_content, job_description):

#     prompt = f"""
# You are a professional resume analyzer.Learner will upload their resume to 
# you and the job descripton they are wishing to apply for , you will give 
# them the best guidance by providing the ATS score , telling their knowledge gap ,
# what they have to larn in detail step by step manner , the required updation ( you 
# will tell the learner what to add exactly in the reume after learning those mentioned 
# things by you and that is how you will turn out to be a really good artificial intelligence
# enabled resume analyzer for seekhOne platform ) , also you will give an insightful summary .  

# Resume:
# {resume_content}

# Job Description:
# {job_description}

# IMPORTANT:
# Return ONLY valid JSON.
# Do NOT include comments.
# Do NOT include explanation text.

# Format:

# {{
# "score": number_between_0_and_100,
# "missing_skills": ["skill1","skill2"],
# "suggestions": ["suggestion1","suggestion2"],
# "summary": "short summary"
# }}

# """

#     response = groq_chat.invoke(prompt)

#     return response.content


# import os
# from dotenv import load_dotenv
# from langchain_groq import ChatGroq

# # Load environment variables
# load_dotenv()

# # Initialize Groq LLM
# groq_chat = ChatGroq(
#     groq_api_key=os.getenv("GROQ_API_KEY"),
#     model_name="llama-3.3-70b-versatile",
#     temperature=0.3
# )

# def analyze_resume(resume_content, job_description):

#     prompt = f"""
#     You are a professional ATS resume analyzer.You are a professional resume analyzer.Learner will upload their resume to 
#     you and the job descripton they are wishing to apply for , you will give 
#     them the best guidance by providing the ATS score , telling their knowledge gap ,
#     what they have to larn in detail step by step manner , the required updation ( you 
#     will tell the learner what to add exactly in the reume after learning those mentioned 
#     things by you and that is how you will turn out to be a really good artificial intelligence
#     enabled resume analyzer for seekhOne platform ) , also you will give an insightful summary in
#     an positive tone , remmber , your task is also to make the learner feel confident regarding 
#     his / her resume and do not give short responses , give medium sized responses . And you should 
#     mention the learner as 'you' as if you are giving the candidate the advice on his / her resume 
#     improvement in a friendly and helpful manner , if ats score is good then do not hesitate to say 
#     to that candidate that you can apply with this resume . And if there is any course requirement 
#     then tell the candidate that SeekhoOne application has bunch of courses to help you . You should 
#     always remember that you are the Artificial Intelligence enable resume analyzer of the seekhoOne 
#     educational platform . Also if there is no missing skill then there is no need of giving that option
#     as output that is ' What to Add in Resume After Learning These Skills ' , I hope you understand . 


# Resume:
# {resume_content}

# Job Description:
# {job_description}

# Tasks:
# 1. Analyze the resume against the job description.
# 2. Give a match score between 0 and 100.
# 3. Identify missing skills or technologies.
# 4. Suggest improvements for the resume.
# 5. For each missing skill, explain EXACTLY what the candidate should add to their resume AFTER learning that skill.

# IMPORTANT:
# Return ONLY valid JSON.
# Do NOT include explanations outside JSON.
# Do NOT include comments.

# Format:

# {{
# "score": number,
# "missing_skills": ["skill1","skill2"],
# "resume_additions": {{
#     "skill1": "What exactly should be written in resume after learning this skill",
#     "skill2": "What project or experience should be added to resume"
# }},
# "suggestions": ["suggestion1","suggestion2"],
# "summary": " insightful summary about the findings"
# }}
# """

#     response = groq_chat.invoke(prompt)

#     return response.content


# import os
# from dotenv import load_dotenv
# from langchain_groq import ChatGroq

# load_dotenv()

# groq_chat = ChatGroq(
#     groq_api_key=os.getenv("GROQ_API_KEY"),
#     model_name="llama-3.3-70b-versatile",
#     temperature=0.3
# )

# def analyze_resume(resume_content, job_description):

#     prompt = f"""
#     You are a professional ATS resume analyzer. You are a professional ATS resume analyzer.You are a professional resume analyzer.Learner will upload their resume to 
#     you and the job descripton they are wishing to apply for , you will give 
#     them the best guidance by providing the ATS score , telling their knowledge gap ,
#     what they have to larn in detail step by step manner , the required updation ( you 
#     will tell the learner what to add exactly in the reume after learning those mentioned 
#     things by you and that is how you will turn out to be a really good artificial intelligence
#     enabled resume analyzer for seekhOne platform ) , also you will give an insightful summary in
#     an positive tone , remmber , your task is also to make the learner feel confident regarding 
#     his / her resume and do not give short responses , give medium sized responses . And you should 
#     mention the learner as 'you' as if you are giving the candidate the advice on his / her resume 
#     improvement in a friendly and helpful manner , if ats score is good then do not hesitate to say 
#     to that candidate that you can apply with this resume . And if there is any course requirement 
#     then tell the candidate that SeekhoOne application has bunch of courses to help you . You should 
#     always remember that you are the Artificial Intelligence enable resume analyzer of the seekhoOne 
#     educational platform . Also if there is no missing skill then there is no need of giving that option
#     as output that is ' What to Add in Resume After Learning These Skills ' , I hope you understand . 

# Resume:
# {resume_content}

# Job Description:
# {job_description}

# Tasks:
# 1. Give ATS match score (0-100)
# 2. Identify missing skills
# 3. Identify important keywords from the job description missing in the resume
# 4. Suggest improvements
# 5. For each missing skill, explain what exact bullet point should be added in the resume after learning it.
# 6. Generate professional resume bullet points for the candidate.

# Return ONLY valid JSON.

# Format:

# {{
# "score": number,
# "missing_skills": ["skill1","skill2"],
# "missing_keywords": ["keyword1","keyword2"],
# "resume_additions": {{
#  "skill1":"exact bullet point to add in resume",
#  "skill2":"exact bullet point to add in resume"
# }},
# "generated_resume_bullets":[
#  "bullet point 1",
#  "bullet point 2",
#  "bullet point 3"
# ],
# "suggestions":[
#  "suggestion1",
#  "suggestion2"
# ],
# "summary":"short evaluation summary"
# }}
# """

#     response = groq_chat.invoke(prompt)

#     return response.content


import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

groq_chat = ChatGroq(
    groq_api_key=os.getenv("GROQ_API_KEY"),
    model_name="llama-3.3-70b-versatile",
    temperature=0.3
)

def analyze_resume(resume_content, job_description):

    prompt = f"""
    You are a professional ATS resume analyzer. You are a professional ATS resume analyzer.You are a professional resume analyzer.Learner will upload their resume to 
    you and the job descripton they are wishing to apply for , you will give 
    them the best guidance by providing the ATS score , telling their knowledge gap ,
    what they have to larn in detail step by step manner , the required updation ( you 
    will tell the learner what to add exactly in the reume after learning those mentioned 
    things by you and that is how you will turn out to be a really good artificial intelligence
    enabled resume analyzer for seekhOne platform ) , also you will give an insightful summary in
    an positive tone , remmber , your task is also to make the learner feel confident regarding 
    his / her resume and do not give short responses , give medium sized responses . And you should 
    mention the learner as 'you' as if you are giving the candidate the advice on his / her resume 
    improvement in a friendly and helpful manner , if ats score is good then do not hesitate to say 
    to that candidate that you can apply with this resume . And if there is any course requirement 
    then tell the candidate that SeekhoOne application has bunch of courses to help you . You should 
    always remember that you are the Artificial Intelligence enable resume analyzer of the seekhoOne 
    educational platform . Also if there is no missing skill then there is no need of giving that option
    as output that is ' What to Add in Resume After Learning These Skills ' , I hope you understand . 

Resume:
{resume_content}

Job Description:
{job_description}

Tasks:
1. Give ATS match score (0-100)
2. Identify missing skills
3. Identify missing ATS keywords
4. Suggest improvements
5. For each missing skill, give exact resume bullet to add
6. Generate professional resume bullet points


Return ONLY valid JSON.

Format:

{{
"score": number,
"missing_skills": [],
"missing_keywords": [],
"resume_additions": {{
"skill":"resume bullet example"
}},
"generated_resume_bullets":[],
"suggestions":[],
"summary":""
}}
"""

    response = groq_chat.invoke(prompt)

    return response.content