import streamlit as st
import os

from dotenv import load_dotenv
from pypdf import PdfReader

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate


load_dotenv()

api_key = os.getenv("AQ.Ab8RN6LXbE1hkV781rSsOaSJrM0oQ3l8qOi9xLS2oGzIxTnNVg")


if not api_key:
    st.error("API Key not found. Add GOOGLE_API_KEY in .env file")
    st.stop()


# Gemini Model

llm = ChatGoogleGenerativeAI(
    model="gemini-1.5-flash",
    google_api_key=api_key,
    temperature=0.3
)


st.title("📚 AI Research Paper Assistant")


uploaded_file = st.file_uploader(
    "Upload Research Paper PDF",
    type="pdf"
)


if uploaded_file:


    pdf_reader = PdfReader(uploaded_file)

    text = ""

    for page in pdf_reader.pages:
        text += page.extract_text()


    st.success("PDF uploaded successfully")


    task = st.selectbox(
        "Choose Analysis",
        [
            "Generate Abstract Summary",
            "Extract Key Findings",
            "Identify Keywords",
            "Generate Research Questions",
            "Explain Difficult Concepts"
        ]
    )


    prompt = f"""

You are an AI research assistant.

Analyze the following research paper:

{text}


Task:
{task}


Give a clear and detailed answer.

"""


    if st.button("Analyze Paper"):

        response = llm.invoke(prompt)

        st.subheader(task)

        st.write(response.content)
