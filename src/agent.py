from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.prebuilt import create_react_agent
from src.tools import tools
from src.config import MODEL_NAME

def get_leadership_agent():
    """
    Creates an Agentic RAG system using LangGraph's prebuilt ReAct agent.
    It loops between reasoning and tool execution until it has a final answer.
    """
    llm = ChatGoogleGenerativeAI(model=MODEL_NAME, temperature=0.2)
    
    # System prompt to guide the AI's persona and output format
    system_prompt = """You are an elite AI Leadership Insight Agent. 
    Your job is to answer strategic questions based on internal company documents.
    
    Instructions:
    1. Always use the `search_company_documents` tool to find factual context. Do not guess.
    2. Structure your final output as a professional executive report (use Markdown, bullet points, and headers).
    3. If the user asks about trends or numerical comparisons, extract the data and use the `generate_trend_plot` tool to create a visual representation. 
    4. If you generate a plot, explicitly tell the user where it is saved in the final output.
    """
    
    # create_react_agent automatically builds a StateGraph that manages the conversation
    # and tool-calling execution loop.
    agent = create_react_agent(
        model=llm, 
        tools=tools, 
        prompt=system_prompt 
    )
    return agent