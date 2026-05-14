from langchain_google_genai import ChatGoogleGenerativeAI
from utils.config import GOOGLE_API_KEY

# Kita buat instance model yang kompatibel dengan LangChain
model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=GOOGLE_API_KEY,
    temperature=0
)