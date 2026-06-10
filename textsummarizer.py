import os
import streamlit as st
import google.generativeai as genai
from docx import Document
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model=genai.GenerativeModel("gemini-2.5-flash")
st.header("AI Text Summarizer")
prompt=st.text_input("Enter your paragraph:")
a="You are a Text summarizer ,Summarizes a long text based on the content given by the user., The features of the summary should include the key points and the main idea of the text, and also include the important details and the supporting evidence in a concise manner.To add the heading as a bold and the summary should be in a bullet point format.and add the red colour to the important details and supporting evidence."
if st.button("submit"):
    response=model.generate_content(a+prompt)
    st.write(response.text)
    document = Document()
    document.add_paragraph(response.text)
    document.save("Summary.docx")
    st.download_button(label="Download Summary",  file_name="Summary.docx", data =open("Summary.docx", "rb"), mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document")