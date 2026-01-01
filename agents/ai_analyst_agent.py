import os
from dotenv import load_dotenv

from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq

load_dotenv()

def analyze_job(job_text: str) -> str:
    """
    AI Analyst Agent using LangChain (LCEL) + Groq
    """

    llm = ChatGroq(
        groq_api_key=os.getenv("GROQ_API_KEY"),
        model_name="llama-3.1-8b-instant",
        temperature=0.2
    )

    prompt = PromptTemplate(
        input_variables=["job_text"],
        template="""
You are an AI job analyst.

From the job description below:
1. Decide if this is a REAL job posting or just an aggregator page.
2. Extract required skills (comma separated).
3. Give a short 2-line summary.

Job Description:
{job_text}

Return format:
Real Job: Yes/No
Skills:
Summary:
"""
    )

    # ✅ LangChain LCEL (modern approach)
    chain = prompt | llm

    result = chain.invoke({"job_text": job_text})

    return result.content
