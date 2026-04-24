import argparse
from pathlib import Path
from dotenv import load_dotenv
from pipeline import process_folder

load_dotenv()


def main():
    parser = argparse.ArgumentParser(description="Invoice intelligence pipeline")
    parser.add_argument("--input", required=True, help="Folder containing invoice PDFs")
    args = parser.parse_args()

    folder = Path(args.input)
    if not folder.is_dir():
        raise SystemExit(f"Not a directory: {folder}")

    process_folder(folder)


if __name__ == "__main__":
    main()
