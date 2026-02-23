import os
import matplotlib.pyplot as plt
from langchain_core.tools import tool
from langchain_community.vectorstores import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from src.config import VECTOR_STORE_DIR, EMBEDDING_MODEL, PLOTS_DIR

# 1. Retriever Tool
@tool
def search_company_documents(query: str) -> str:
    """Useful for answering questions about company performance, risks, departments, and strategy."""
    embeddings = GoogleGenerativeAIEmbeddings(model=EMBEDDING_MODEL)
    db = Chroma(persist_directory=VECTOR_STORE_DIR, embedding_function=embeddings)
    retriever = db.as_retriever(search_kwargs={"k": 3})
    docs = retriever.invoke(query)
    return "\n\n".join([doc.page_content for doc in docs])

# 2. Plotting Tool
@tool
def generate_trend_plot(x_labels: list[str], y_values: list[float], title: str, filename: str) -> str:
    """
    Generates a bar chart or line plot for trends (e.g., revenue over time).
    Pass in x_labels (e.g., ['Q1', 'Q2']), y_values (e.g., [1.2, 1.5]), a title, and a filename (e.g., 'revenue.png').
    """
    plt.figure(figsize=(8, 5))
    plt.plot(x_labels, y_values, marker='o', linestyle='-', color='b')
    plt.title(title)
    plt.xlabel("Time/Category")
    plt.ylabel("Value")
    plt.grid(True)
    
    filepath = os.path.join(PLOTS_DIR, filename)
    plt.savefig(filepath)
    plt.close()
    
    return f"Plot successfully generated and saved to {filepath}. Please mention this file path in your final report."

tools = [search_company_documents, generate_trend_plot]