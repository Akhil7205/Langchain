from langchain_huggingface import ChatHuggingFace,HuggingFaceEndpoint
import os
from dotenv import load_dotenv
load_dotenv()
api_token = os.getenv("HUGGINGFACEHUB_API_TOKEN")
llm=HuggingFaceEndpoint(
    repo_id="meta-llama/Meta-Llama-3-8B-Instruct",
    task='text-generation',
    temperature=0.7,
   huggingfacehub_api_token=api_token
   )
model=ChatHuggingFace(llm=llm)
response=model.invoke('what is india')
print(response.content)


