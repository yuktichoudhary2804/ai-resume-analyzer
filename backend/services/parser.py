import pdfplumber
import docx

def extract_text_from_pdf(file_path):
    text = ""
    with pdfplumber.open(file_path) as pdf:
       for i, page in enumerate(pdf.pages):
            extracted_text = page.extract_text()
            print(f"\n--- PAGE {i+1} ---\n")
            print(extracted_text)
            if extracted_text:
                text += extracted_text + "\n"
    return text

def extract_text_from_docs(file_path):
    doc = docx.Document(file_path)
    return "\n".join([para.text for para in doc.paragraphs])

def extract_text(file_path):
    if file_path.endswith(".pdf"):
        return extract_text_from_pdf(file_path)
    
    elif file_path.endswith(".docx"):
        return extract_text_from_docs(file_path)
    
    else:
        raise ValueError("Unsuppoeted file format")
    
def parse_resume(file_path):
    text = extract_text(file_path)
    return {
        "text_preview": text[:1000],
        "total_characters": len(text)
    }