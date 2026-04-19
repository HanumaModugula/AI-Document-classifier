import streamlit as st
import pandas as pd
from pdf_reader import extract_text_from_pdf
from ai_extractor import extract_document_data

st.set_page_config(
    page_title="AI Document Classifier",
    page_icon="📄",
    layout="wide",
)

st.title("🤖 AI-Powered Document Classifier")
st.caption(
    "Upload an invoice, purchase order, delivery note, or receipt. "
    "The AI will classify the document and extract key fields automatically."
)

st.divider()

with st.sidebar:
    st.header("About")
    st.write("Uses Llama 3.3 via Groq API.")
    st.write("Powered by Groq, pdfplumber, Streamlit")

uploaded_file = st.file_uploader("Choose a PDF file", type="pdf")

if uploaded_file is not None:

    with st.spinner("📖 Reading PDF..."):
        try:
            document_text = extract_text_from_pdf(uploaded_file)
        except Exception as e:
            st.error(f"Could not read PDF: {e}")
            st.stop()

    if not document_text.strip():
        st.warning("No text extracted. Scanned PDF may need OCR.")
        st.stop()

    with st.spinner("🤖 AI analyzing document..."):
        result = extract_document_data(document_text)

    if "error" in result:
        st.error(result["error"])
        st.stop()

    st.success(
        f"Document classified as: {result.get('document_type', 'Unknown')}"
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Document Type", result.get("document_type", "N/A"))
        st.metric("Vendor", result.get("vendor_name") or "N/A")

    with col2:
        st.metric("Document Number", result.get("document_number") or "N/A")
        st.metric("Date", result.get("document_date") or "N/A")

    with col3:
        st.metric("Total Amount", str(result.get("total_amount") or "N/A"))
        st.metric("Due Date", result.get("due_date") or "N/A")

    st.divider()

    line_items = result.get("line_items") or []

    if line_items:
        st.subheader("📋 Line Items")
        df = pd.DataFrame(line_items)
        st.dataframe(df, use_container_width=True)

    with st.expander("🔍 Full JSON"):
        st.json(result)

    with st.expander("📄 Raw Text"):
        st.text(document_text)

else:
    st.info("👆 Upload a PDF to get started")