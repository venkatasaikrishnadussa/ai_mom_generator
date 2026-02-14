import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
print(sys.path)
import streamlit as st
import streamlit.components.v1 as components

from src.template_parser import extract_placeholders
from src.mom_generator import MOMGenerator
import json
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s %(levelname)s %(message)s',
    handlers=[logging.FileHandler("mom_generator.log"), logging.StreamHandler()]
)

st.set_page_config(page_title="AI MOM Generator", layout="wide")
st.title("AI-Powered Meeting Minutes (MOM) Generator")

with st.sidebar:
    st.header("Configuration")
    openai_api_key = st.text_input("OpenAI API Key", type="password")

st.header("1. Upload Files")
transcript_file = st.file_uploader("Upload Meeting Transcript (txt)", type=["txt"])
template_file = st.file_uploader("Upload MOM HTML Template", type=["html"])
placeholder_desc_file = st.file_uploader("Upload Placeholder Descriptions (JSON: {placeholder: description})", type=["json"])

if st.button("Generate MOM"):
    if not (openai_api_key and transcript_file and template_file and placeholder_desc_file):
        st.error("Please provide all required inputs and your OpenAI API key.")
    else:
        transcript = transcript_file.read().decode("utf-8")
        template_html = template_file.read().decode("utf-8")
        placeholder_descriptions = json.load(placeholder_desc_file)
        logging.info(f"[UPLOAD] Transcript first 200 chars: {transcript[:200]}")
        logging.info(f"[UPLOAD] Template first 200 chars: {template_html[:200]}")
        logging.info(f"[UPLOAD] Placeholder Descriptions: {placeholder_descriptions}")
        mom_gen = MOMGenerator(openai_api_key)
        with st.spinner("Generating MOM using GPT-4o..."):
            filled_html = mom_gen.generate_mom_html(transcript, template_html, placeholder_descriptions)
        st.success("MOM Generated!")
        st.header("2. Generated MOM Preview")
        components.html(filled_html, height=600, scrolling=True)
        st.download_button("Download MOM as HTML", data=filled_html, file_name="generated_mom.html", mime="text/html") 