import langchain
from dotenv import load_dotenv
import os
load_dotenv()

# google gemini , groq , mistral chat model

# ------ using init_chat_model -------- (can use any models api just need to import that model)

# from langchain.chat_models import init_chat_model

# model = init_chat_model("groq: openai/gpt-oss-120b")

# response = model.invoke("What is rag in simple words ?")

# print(response.content)

# # ------ chat_models -----
# from langchain_google_genai import ChatGoogleGenerativeAI
# model = ChatGoogleGenerativeAI(model="gemini-3.7-flash")
# response = model.invoke("What is LLM ?")
# print(response.text)

from langchain_mistralai import ChatMistralAI

llm = ChatMistralAI(
    model="mistral-small-2506",
    temperature=0
)

print(llm.invoke("what is python").content)