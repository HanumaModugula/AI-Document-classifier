import pdfplumber
 
def extract_text_from_pdf(pdf_file):
    """
    Extract all text from a PDF file.
    pdf_file can be a file path (string) or a file-like object from Streamlit.
    Returns the full text as a single string.
    """
    text = ""
    with pdfplumber.open(pdf_file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text.strip()
 
 
if __name__ == "__main__":
    # Quick test — run: python pdf_reader.py
    import sys
    if len(sys.argv) > 1:
        result = extract_text_from_pdf(sys.argv[1])
        print(result[:500])  # first 500 characters
    else:
        print("Usage: python pdf_reader.py path/to/file.pdf")
