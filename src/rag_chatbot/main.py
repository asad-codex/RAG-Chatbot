from rag_chatbot.pdf_loader import extract_pages
from rag_chatbot.chunker import text_splitter
from rag_chatbot.embedder import embedder
from rag_chatbot.vector_store import save_chunk
from rag_chatbot.rag import ask_question

pages = extract_pages('technova-employee-handbook.pdf')
chunk = text_splitter(pages)
save_chunk(chunk)

question = input("Apna Sawal Likho: ")
answer , results = ask_question(question)
print(answer)
print("Source page:", results[0].metadata['page_number'])