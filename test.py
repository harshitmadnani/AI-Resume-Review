from dotenv import load_dotenv
import os

load_dotenv()

print("PROJECT =", os.getenv("LANGCHAIN_PROJECT"))
print("TRACING =", os.getenv("LANGCHAIN_TRACING_V2"))
print("ENDPOINT =", os.getenv("LANGCHAIN_ENDPOINT"))
print("KEY EXISTS =", os.getenv("LANGCHAIN_API_KEY") is not None)