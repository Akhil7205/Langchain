from langchain_google_genai import ChatGoogleGenerativeAI
import os
from dotenv import load_dotenv
load_dotenv()
google_api_key = os.getenv("GOOGLE_API_KEY")
llm=ChatGoogleGenerativeAI(
    model='gemini-2.5-flash',
    temperature=0.7,
    api_key=google_api_key, 
    # max_output_tokens=1024,
    max_output_token=1000,
    top_p=0.9,
)

response=llm.invoke('what is india')
print(response.content)

