from langchain_text_splitters import RecursiveCharacterTextSplitter
from rag_chatbot.pdf_loader import extract_pages

def text_splitter(pages):
    splitter = RecursiveCharacterTextSplitter(chunk_size=800,chunk_overlap=100)

    all_chunks = []

    for page in pages:
        chunks = splitter.split_text(page['text'])

        for chunk in chunks:
            all_chunks.append(
                {
                    'page_number': page['page_number'],
                    'text':chunk
                }
            )
    return all_chunks    


pages = extract_pages('technova-employee-handbook.pdf')
chunk = text_splitter(pages)
print("Total Chunk: ",len(chunk))
print(chunk[13])   