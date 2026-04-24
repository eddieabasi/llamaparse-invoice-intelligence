import os
import json
import tempfile
from pathlib import Path
import streamlit as st
from dotenv import load_dotenv
from pipeline import build_parser, parse_invoice, extract_and_validate

load_dotenv()

st.set_page_config(page_title="Invoice Intelligence", page_icon="🧾", layout="wide")

st.title("🧾 Invoice Intelligence Pipeline")
st.caption("Upload an invoice PDF or image — get structured data back instantly.")

uploaded = st.file_uploader(
    "Drop your invoice here",
    type=["pdf", "png", "jpg", "jpeg"],
    help="Supports digital PDFs, scanned invoices, and receipt photos.",
)

if uploaded:
    with tempfile.NamedTemporaryFile(delete=False, suffix=Path(uploaded.name).suffix) as tmp:
        tmp.write(uploaded.read())
        tmp_path = Path(tmp.name)

    col1, col2 = st.columns([1, 2])

    with col1:
        st.subheader("Document")
        if uploaded.type != "application/pdf":
            st.image(uploaded)
        else:
            st.info(f"📄 {uploaded.name}")

    with col2:
        with st.spinner("Parsing invoice with LlamaParse..."):
            try:
                parser = build_parser()
                raw = parse_invoice(tmp_path, parser)
                invoice, needs_review = extract_and_validate(raw)

                confidence_pct = int(invoice.confidence * 100)
                badge_color = "green" if confidence_pct >= 85 else "orange" if confidence_pct >= 70 else "red"
                st.markdown(
                    f"**Confidence:** :{badge_color}[{confidence_pct}%]"
                    + (" ⚠️ Flagged for review" if needs_review else " ✅ Auto-approved")
                )

                st.subheader("Extracted Data")
                meta = {
                    "Vendor": invoice.vendor_name,
                    "Invoice #": invoice.invoice_number or "—",
                    "Invoice Date": invoice.invoice_date or "—",
                    "Due Date": invoice.due_date or "—",
                    "Currency": invoice.currency,
                    "Subtotal": f"{invoice.subtotal:,.2f}" if invoice.subtotal else "—",
                    "Tax": f"{invoice.tax:,.2f}" if invoice.tax else "—",
                    "Total": f"{invoice.total:,.2f}",
                }
                for k, v in meta.items():
                    st.markdown(f"**{k}:** {v}")

                if invoice.line_items:
                    st.subheader("Line Items")
                    import pandas as pd
                    df = pd.DataFrame([li.model_dump() for li in invoice.line_items])
                    st.dataframe(df, use_container_width=True)

                st.download_button(
                    "⬇️ Download JSON",
                    data=invoice.model_dump_json(indent=2),
                    file_name=f"{uploaded.name}.json",
                    mime="application/json",
                )
            except Exception as e:
                st.error(f"Parsing failed: {e}")
            finally:
                tmp_path.unlink(missing_ok=True)
