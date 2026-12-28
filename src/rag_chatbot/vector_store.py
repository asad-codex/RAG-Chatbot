from langchain_chroma import Chroma
from rag_chatbot.embedder import model
from langchain_core.documents import Document
from rag_chatbot.pdf_loader import extract_pages
from rag_chatbot.chunker import text_splitter

vector_store = Chroma(
    collection_name = "handbook",
    embedding_function = model,
    persist_directory = "chroma_db"
)

def save_chunk(chunks):
    docs = []
    for chunk in chunks:
        doc = Document(
            page_content = chunk['text'],
            metadata = {'page_number':chunk['page_number']}
        )
        docs.append(doc)
    vector_store.add_documents(docs)

def search_chunks(question):
    retriever = vector_store.as_retriever(search_kwarts={'k':3})
    result = retriever.invoke(question)
    return result        

pages = extract_pages('technova-employee-handbook.pdf')
chunk = text_splitter(pages)
save_chunk(chunk)

results = search_chunks('how many annual leave days do employee get?')
print(results[0].page_content)
print(results[0].metadata)