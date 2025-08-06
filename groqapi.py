from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq

import streamlit as st
import os
from dotenv import load_dotenv

load_dotenv()
os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")
##Langsmith tracking
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")

#Prompt Template
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant. Please respond to the user queries"),
    ("user", "Questions:{question}")
]
)

# Initialize Groq LLM
llm = ChatGroq(model="llama3-8b-8192")

output_parser = StrOutputParser()
chain = prompt|llm|output_parser

## streamlit framework
st.title('LANGCHAIN Demo with GROQ LLAMA3 API')
input_text = st.text_input('Search the topic you want')

if input_text:
    input_text = input_text.strip()
    st.write(chain.invoke({'question': input_text}))