import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

response = client.models.generate_content(
    model="gemini-helium",
    contents="请用中、英、日三种语言，各写一句鼓励我完成 7 天 AI 项目冲刺的话。",
)
print(response.text)
