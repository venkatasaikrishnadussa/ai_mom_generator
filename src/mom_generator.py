from typing import Dict
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
import logging
from pydantic import SecretStr

class MOMGenerator:
    def __init__(self, openai_api_key: str):
        self.llm = ChatOpenAI(model="gpt-4o", api_key=SecretStr(openai_api_key))

    def generate_mom_html(self, transcript: str, template_html: str, placeholder_descriptions: Dict[str, str]) -> str:
        """
        Use the LLM to generate the full MOM HTML content directly, given the transcript, template, and placeholder descriptions.
        """
        prompt = (
            "You are an assistant that generates a complete Meeting Minutes (MOM) HTML document. "
            "You will be given a meeting transcript, an HTML template with placeholders (e.g., {{action_items}}), "
            "and a description for each placeholder. Replace all placeholders with appropriate content based on the transcript and descriptions. "
            "Return the final HTML with all placeholders filled. Do not include any explanations or extra text, only the HTML.\n"
            f"\nMeeting Transcript:\n{transcript}\n"
            f"\nHTML Template:\n{template_html}\n"
            f"\nPlaceholder Descriptions (JSON):\n{placeholder_descriptions}\n"
        )
        logging.info(f"[LLM HTML PROMPT] {prompt[:1000]}...")
        response = self.llm.invoke(prompt)
        content = getattr(response, 'content', str(response))
        logging.info(f"[LLM HTML RESPONSE] First 200 chars: {content[:200]}")
        return content.strip() 