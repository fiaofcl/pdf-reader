from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.checkpoint.memory import MemorySaver
from langchain_core.messages import (
    BaseMessage,
    HumanMessage,
    AIMessage,
)
from openai import OpenAI
from langchain_groq import ChatGroq
from langchain_google_genai import ChatGoogleGenerativeAI

from typing import TypedDict, Annotated
from dotenv import load_dotenv
import os

load_dotenv()

class ChatState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]

gpt_model = ChatGroq(
    model="openai/gpt-oss-20b",
    api_key=os.getenv("GPT_KEY")
)
gemini_model = ChatGoogleGenerativeAI(
    model="gemini-3.1-flash-lite",
    google_api_key=os.getenv("GEMINI_KEY")
)
x=gemini_model.invoke("hi")
print(x.content)
