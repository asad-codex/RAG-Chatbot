import streamlit as st
from rag_chatbot.rag import ask_question

st.title("RAG Chatbot")
st.write("Handbook se sawal poochho")

question = st.text_input("Apna sawal likho:")

if st.button("Jawab do"):
    answer, results = ask_question(question)
    st.write(answer)
    st.write("Source page:", results[0].metadata['page_number'])