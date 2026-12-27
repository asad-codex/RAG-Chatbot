from langchain_community.document_loaders import PyPDFLoader

def extract_pages(file_path):
    loader = PyPDFLoader(file_path)
    docs = loader.load()

    pages = []
    total_pages = len(docs)

    for i in range (total_pages):
        page_no = docs[i].metadata['page']+1

        content = docs[i].page_content
           
        pages.append({
            "Page_number": page_no,
            "text":content
        })
    return pages

pages = extract_pages('technova-employee-handbook.pdf')
print("Total Pages: ",len(pages))
print("Content:",pages[0]['text'])
