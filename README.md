# LlamaParse — Invoice & Receipt Intelligence Pipeline

Automates extraction of structured data from PDF invoices, scanned receipts, and supplier statements using LlamaParse and LlamaIndex.

## What it does
- Parses any invoice PDF (digital or scanned) into structured JSON
- Extracts: vendor, invoice date, due date, line items, totals, tax, currency
- Confidence scoring — flags low-confidence fields for human review
- Batch ingestion from local folder, S3, or Google Drive
- Output: JSON ready for ERP/accounting system (QuickBooks, Xero, NetSuite)

## Stack
- **Parser:** LlamaParse (PDF, image, XLSX)
- **Orchestration:** LlamaIndex Python
- **Extraction schema:** Pydantic + LlamaParse JSON mode
- **Storage:** PostgreSQL / Supabase

## Quickstart

```bash
pip install -r requirements.txt
cp .env.example .env   # add your LLAMA_CLOUD_API_KEY
python main.py --input ./sample_invoices/
```

## Project structure
```
.
├── main.py              # CLI entry point
├── pipeline.py          # Core parse + extract pipeline
├── schema.py            # Pydantic invoice schema
├── requirements.txt
├── .env.example
└── sample_invoices/     # Drop test PDFs here
```
