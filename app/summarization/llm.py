import os
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from app.summarization.schema import ClusterSummarySchema, WeeklyReportLLMOutput
from app.config.config import TEMPERATURE, MAX_OUTPUT_TOKENS, MODEL_NAME

load_dotenv()

def get_llm():

    return ChatGoogleGenerativeAI(
        model=MODEL_NAME,
        temperature=float(TEMPERATURE),
        max_output_tokens=int(MAX_OUTPUT_TOKENS),
        api_key=os.getenv("GOOGLE_API_KEY"))

def get_cluster_summarizer_llm():
    """LLM với structured output cho cluster summarization"""
    llm = get_llm()
    return llm.with_structured_output(ClusterSummarySchema)


def get_report_llm():
    """LLM với structured output cho weekly report"""
    llm = get_llm()
    return llm.with_structured_output(WeeklyReportLLMOutput)

