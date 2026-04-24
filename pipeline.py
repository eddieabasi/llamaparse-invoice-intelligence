import os
import json
from pathlib import Path
from llama_parse import LlamaParse
from schema import Invoice

CONFIDENCE_THRESHOLD = 0.75


def build_parser() -> LlamaParse:
    return LlamaParse(
        api_key=os.environ["LLAMA_CLOUD_API_KEY"],
        result_type="json",
        parsing_instruction=(
            "Extract all invoice fields: vendor name, invoice number, invoice date, "
            "due date, currency, line items (description, quantity, unit price, total), "
            "subtotal, tax, and grand total. Return structured JSON."
        ),
    )


def parse_invoice(file_path: Path, parser: LlamaParse) -> dict:
    docs = parser.load_data(str(file_path))
    raw = json.loads(docs[0].text) if docs else {}
    return raw


def extract_and_validate(raw: dict) -> tuple[Invoice, bool]:
    invoice = Invoice(**raw)
    needs_review = invoice.confidence < CONFIDENCE_THRESHOLD
    return invoice, needs_review


def process_folder(folder: Path) -> None:
    parser = build_parser()
    pdf_files = list(folder.glob("*.pdf")) + list(folder.glob("*.png")) + list(folder.glob("*.jpg"))

    approved, flagged = [], []

    for f in pdf_files:
        print(f"Parsing {f.name}...")
        raw = parse_invoice(f, parser)
        invoice, needs_review = extract_and_validate(raw)
        (flagged if needs_review else approved).append((f.name, invoice))

    print(f"\nAuto-approved: {len(approved)}")
    for name, inv in approved:
        print(f"  {name}: {inv.vendor_name} — {inv.currency} {inv.total}")

    print(f"\nFlagged for review: {len(flagged)}")
    for name, inv in flagged:
        print(f"  {name}: confidence={inv.confidence:.2f}")
