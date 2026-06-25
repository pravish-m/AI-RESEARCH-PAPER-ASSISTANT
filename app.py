import streamlit as st
import os


from pypdf import PdfReader

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from config import GOOGLE_API_KEY, MODEL_NAME, TEMPERATURE



# Gemini Model

model = ChatGoogleGenerativeAI(
    model=MODEL_NAME,
    google_api_key=GOOGLE_API_KEY,
    temperature=TEMPERATURE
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

        response = model.invoke(prompt)

        st.subheader(task)

        st.write(response.content)
