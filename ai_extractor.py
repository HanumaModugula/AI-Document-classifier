import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

MODEL_NAME = "llama-3.3-70b-versatile"


def extract_document_data(document_text):

    prompt = f"""
You are an expert document analyst specializing in business documents.

Analyze the following document text and extract structured information.

Classify the document as one of:
- Invoice
- Purchase Order
- Delivery Note
- Receipt
- Credit Note
- Other

Extract these fields. If missing, return null.

Return ONLY valid JSON:

{{
  "document_type": "string",
  "confidence": "High/Medium/Low",
  "vendor_name": "string or null",
  "vendor_address": "string or null",
  "customer_name": "string or null",
  "document_number": "string or null",
  "document_date": "string or null",
  "due_date": "string or null",
  "currency": "string or null",
  "subtotal": null,
  "tax_amount": null,
  "total_amount": null,
  "line_items": [],
  "payment_terms": "string or null",
  "notes": "string or null"
}}

DOCUMENT TEXT:
---
{document_text}
---

Return ONLY JSON.
"""

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": prompt}],
        response_format={"type": "json_object"},
        temperature=0.1,
        max_tokens=2000,
    )

    raw_response = response.choices[0].message.content

    try:
        return json.loads(raw_response)
    except Exception as e:
        return {"error": str(e), "raw_response": raw_response}


if __name__ == "__main__":
    from pdf_reader import extract_text_from_pdf
    import sys

    if len(sys.argv) > 1:
        text = extract_text_from_pdf(sys.argv[1])
        result = extract_document_data(text)
        print(json.dumps(result, indent=2))
