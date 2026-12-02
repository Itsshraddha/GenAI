import os
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="deepseek-ai/DeepSeek-R1",
    temperature= 0.7,
    max_new_tokens=500
)

model = ChatHuggingFace(llm =llm)
response = model.invoke("write some lines on BTS band")
print(response.content)