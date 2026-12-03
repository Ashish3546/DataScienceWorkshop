from langchain_community.llms import Ollama
import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


prompt = ChatPromptTemplate.from_messages(
   [
        ("system", "You are a helpful AI bot, please respond to the question asked"),
        ("human", "Question: {question}")
    ]

)

# streamlit framework
st.title("this is my first chatbot in collaboration with ollama and gemma2:2b")
input_text = st.text_input("Ask me a question:")

#ollama model integration
llm = Ollama(model="gemma2:2b") #pass any api we want like gemini oepnai or other
output_parser = StrOutputParser()
chain = prompt | llm | output_parser

if input_text:
    st.write(chain.invoke({"question": input_text}))