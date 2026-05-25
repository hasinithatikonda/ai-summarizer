import os
import streamlit as st
from groq import Groq
from dotenv import load_dotenv
from langsmith import traceable

# Load env in case it is run stand-alone, though app.py will load it
load_dotenv()

class GroqSummarizer:
    def __init__(self, api_key: str = None, model: str = None):
        """
        Initializes the Groq Summarizer.
        Attempts to read from provided parameter, streamlit secrets, or environment variable.
        """
        self.api_key = api_key or os.getenv("GROQ_API_KEY") or st.secrets.get("GROQ_API_KEY")
        self.model = model or os.getenv("GROQ_MODEL") or "llama-3.3-70b-versatile"
        
        if self.api_key:
            self.client = Groq(api_key=self.api_key)
        else:
            self.client = None

    def is_configured(self) -> bool:
        """Checks if the Groq Client is correctly instantiated with an API key."""
        return self.client is not None

    @traceable(name="Document Summarize", run_type="llm")
    def summarize(
        self, 
        text: str, 
        summary_type: str = "Executive Summary", 
        length: str = "Medium", 
        tone: str = "Professional", 
        focus_keywords: str = "",
        custom_instructions: str = "",
        temperature: float = 0.3
    ) -> str:
        """
        Generates a tailored summary using the Groq API.
        """
        if not self.is_configured():
            raise ValueError("Groq API key is missing. Please set it in your .env file or the sidebar configuration.")

        if not text.strip():
            raise ValueError("The provided text is empty.")

        # Build detailed system prompting based on options
        system_prompt = (
            "You are an expert, state-of-the-art document intelligence assistant. Your goal is to analyze the "
            "provided document and deliver a high-quality, professional, and precise summary.\n\n"
            "Strictly adhere to the following formatting and stylistic guidelines:\n"
        )
        
        # 1. Summary Type
        if summary_type == "Executive Summary":
            system_prompt += (
                "- Format: Deliver a cohesive, high-level business summary. Include an introductory context, "
                "a synthesis of core challenges or topics, and the final outcomes or conclusions. Use brief paragraphs "
                "and bold key phrases.\n"
            )
        elif summary_type == "Key Points & Action Items":
            system_prompt += (
                "- Format: Deliver a highly structured list. Break it down into 'Key Takeaways' and 'Actionable Insights' "
                "or 'Next Steps'. Use concise, impact-oriented bullet points.\n"
            )
        elif summary_type == "Comprehensive Analysis":
            system_prompt += (
                "- Format: Deliver a detailed, section-by-section analytical breakdown. Include clear thematic headings, "
                "main arguments, supporting details, and data-driven results.\n"
            )
        elif summary_type == "TL;DR":
            system_prompt += (
                "- Format: Provide an ultra-short, highly condensed 1-3 sentence summary capturing only the absolute core message.\n"
            )
            
        # 2. Length Guideline
        if length == "Short":
            system_prompt += "- Length: Be extremely concise. Target approximately 100-150 words.\n"
        elif length == "Medium":
            system_prompt += "- Length: Deliver a balanced summary. Target approximately 250-400 words.\n"
        elif length == "Detailed":
            system_prompt += "- Length: Provide a deep, comprehensive overview. Target approximately 500-800 words.\n"

        # 3. Tone Guideline
        system_prompt += f"- Tone: Adopt a '{tone}' style of writing.\n"
        if tone == "Professional":
            system_prompt += "  * Use formal, precise language, standard business phrasing, and objective reporting.\n"
        elif tone == "Casual / Conversational":
            system_prompt += "  * Use accessible, engaging language. Explain concepts as if speaking directly to an interested reader.\n"
        elif tone == "Technical / Analytical":
            system_prompt += "  * Emphasize data, technical specifications, metrics, exact methodology, and domain-specific terminology.\n"
        elif tone == "Persuasive":
            system_prompt += "  * Use compelling, narrative-driven sentence structures, focusing heavily on outcomes, importance, and future potential.\n"

        # 4. Keyword Focus
        if focus_keywords.strip():
            keywords = [k.strip() for k in focus_keywords.split(",") if k.strip()]
            system_prompt += f"- Keyword Focus: Heavily emphasize and prioritize information, data, and sections related to: {', '.join(keywords)}.\n"

        # 5. Custom Instructions
        if custom_instructions.strip():
            system_prompt += f"- Custom Constraints: {custom_instructions.strip()}\n"

        system_prompt += (
            "\nOutput Format: Return the summary directly in clean, readable GitHub-Flavored Markdown. Do NOT include meta-commentary "
            "like 'Here is the summary:' or 'Based on the text provided...'."
        )

        user_content = f"Please analyze and summarize the following document content:\n\n---\n{text}\n---"

        try:
            response = self.client.chat.completions.create(
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_content}
                ],
                model=self.model,
                temperature=temperature,
                max_tokens=2048
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            raise RuntimeError(f"Groq API Error: {str(e)}")

    @traceable(name="Deep Insights Extraction", run_type="llm")
    def extract_deep_insights(self, text: str) -> str:
        """
        Extracts structured notable insights, quantitative figures, entities, and warnings/risks from the text.
        """
        if not self.is_configured():

            raise ValueError("Groq API key is missing.")

        prompt = (
            "You are a Senior Insights Analyst. Analyze the document provided below and extract deep, "
            "structured insights. Return the output in markdown with the following three distinct sections:\n\n"
            "### 💡 Key Strategic Insights\n"
            "*(3-5 major, non-obvious conceptual breakthroughs, strategic goals, or central arguments from the text)*\n\n"
            "### 📊 Key Metrics & Quantitative Data\n"
            "*(All specific numbers, percentages, financial amounts, growth figures, or counts mentioned, organized as a neat markdown table or bullet list. If none exist, summarize key factual claims)*\n\n"
            "### ⚠️ Risks, Gaps, or Limitations\n"
            "*(Any highlighted concerns, conflicts, risks, omitted details, or limitations mentioned or logically inferred from the text)*\n\n"
            "Do NOT include conversational preambles or postambles. Begin directly with the headers."
        )

        user_content = f"Extract insights from the following text:\n\n---\n{text}\n---"

        try:
            response = self.client.chat.completions.create(
                messages=[
                    {"role": "system", "content": prompt},
                    {"role": "user", "content": user_content}
                ],
                model=self.model,
                temperature=0.2,
                max_tokens=1500
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            raise RuntimeError(f"Groq API Error while extracting insights: {str(e)}")
