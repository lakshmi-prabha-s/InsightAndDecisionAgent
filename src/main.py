from src.agent import get_leadership_agent
from langchain_core.messages import HumanMessage
import os

def main():
    # Check if vector DB exists, if not, warn the user
    if not os.path.exists("./chroma_db"):
        print("Vector database not found. Please run `python -m src.ingest` first.")
        return

    agent = get_leadership_agent()
    
    print("Welcome to the AI Leadership Insight Agent.")
    print("Type 'exit' or 'quit' to stop.\n")
    
    while True:
        user_input = input("Leadership Query > ")
        if user_input.lower() in ['exit', 'quit']:
            break
            
        print("\nAgent is thinking and searching documents...\n")
        
        # Invoke the LangGraph agent
        inputs = {"messages": [HumanMessage(content=user_input)]}
        response = agent.invoke(inputs)
        
        # The final message in the state contains the agent's final response
        final_message = response["messages"][-1].content
        
        print("--- Executive Report ---")
        print(final_message)
        print("------------------------\n")

if __name__ == "__main__":
    main()