from langchain_groq import ChatGroq
from dotenv import load_dotenv
from rag_chatbot.vector_store import search_chunks

load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-20b")

def ask_question(question):
    results = search_chunks(question)

    context = ""

    for doc in results:
        context = context + doc.page_content + '\n\n'

    prompt = f"""
    Answer the question using only the context below.
    If the answer is not in the context, say "I don't know based on the document."

    Context:
    {context}

    Question: {question}
    """

    response = llm.invoke(prompt)
    return response.content, results    

answer, results = ask_question("what is my name")
print(answer)
print("Source page:", results[0].metadata['page_number'])