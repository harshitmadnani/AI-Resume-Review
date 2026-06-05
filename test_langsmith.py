from dotenv import load_dotenv
import os

load_dotenv()

print("Tracing:", os.getenv("LANGCHAIN_TRACING_V2"))
print("Project:", os.getenv("LANGCHAIN_PROJECT"))
print("API Key Exists:", bool(os.getenv("LANGCHAIN_API_KEY")))