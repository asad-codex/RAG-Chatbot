from langchain_huggingface import HuggingFaceEmbeddings
from rag_chatbot.chunker import text_splitter
from rag_chatbot.pdf_loader import extract_pages

model = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

def embedder(texts):
    embeddings = model.embed_documents(texts)
    return embeddings

pages = extract_pages('technova-employee-handbook.pdf')
chunk = text_splitter(pages)

tests = []
for c in chunk:
    tests.append(c['text'])

embed = embedder(tests)
print(len(embed))
print(len(embed[0]))