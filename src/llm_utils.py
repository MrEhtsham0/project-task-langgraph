from langchain_openai import ChatOpenAI
from config import settings


llm = ChatOpenAI(
    model="gpt-4",
    api_key=settings.OPENAI_API_KEY.get_secret_value(),
)