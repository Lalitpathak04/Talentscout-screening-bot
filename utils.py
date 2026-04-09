from PyPDF2 import PdfReader

def extract_text(file):

    try:
        reader = PdfReader(file)
        pdf_text = ""

        for page in reader.pages:
            pdf_text += page.extract_text()
        
        return pdf_text
    
    except Exception as e:
        print(f"Error extracting text from PDF: {e}")
        return None
    