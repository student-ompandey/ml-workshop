



import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Load environment variables from .env file
load_dotenv()

# Initialize ChatGroq with the API key
groq_api_key = os.getenv("GROQ_API_KEY")
if not groq_api_key:
    raise ValueError("GROQ_API_KEY not found in environment variables. Please check your .env file.")

# Initialize the LLM
llm = ChatGroq(
    api_key=groq_api_key,
    model_name="openai/gpt-oss-20b" 
)

print("ChatGroq initialized successfully!")

res = llm.invoke("Hello, how are you?")
print(res.content)

history = []


while True:
    query = input("User: ")
    if query == "exit":
        break
    
    query = {"role" :"user", "content":query}
    history.append(query)
    
    res = llm.invoke(history)
    print(res.content)

    aiRes = {"role": "assistant", "content": res.content}
    history.append(aiRes)