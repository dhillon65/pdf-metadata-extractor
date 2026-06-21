#!/usr/bin/env python3

from pypdf import PdfReader
from pathlib import Path
import argparse
import json
import sys


def extract_metadata(pdf_path):
    """
    Extract metadata from a PDF file.
    """

    try:
        reader = PdfReader(pdf_path)

        metadata = reader.metadata or {}

        data = {
            "File Name": Path(pdf_path).name,
            "Pages": len(reader.pages),
            "Author": metadata.get("/Author", "N/A"),
            "Title": metadata.get("/Title", "N/A"),
            "Subject": metadata.get("/Subject", "N/A"),
            "Creator": metadata.get("/Creator", "N/A"),
            "Producer": metadata.get("/Producer", "N/A"),
            "Creation Date": metadata.get("/CreationDate", "N/A"),
            "Modification Date": metadata.get("/ModDate", "N/A"),
        }

        return data

    except Exception as e:
        print(f"[ERROR] Failed to process PDF: {e}")
        sys.exit(1)


def display_metadata(metadata):
    """
    Print metadata in a readable format.
    """

    print("\n========== PDF METADATA ==========\n")

    for key, value in metadata.items():
        print(f"{key}: {value}")

    print("\n==================================\n")


def save_json(metadata, output_file):
    """
    Save metadata to JSON file.
    """

    output_path = Path(output_file)

    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(metadata, file, indent=4)

    print(f"[+] Metadata saved to: {output_path}")


def main():
    parser = argparse.ArgumentParser(
        description="Extract metadata from PDF files."
    )

    parser.add_argument(
        "pdf_file",
        help="Path to PDF file"
    )

    parser.add_argument(
        "-o",
        "--output",
        help="Save metadata to JSON file"
    )

    args = parser.parse_args()

    pdf_path = Path(args.pdf_file)

    if not pdf_path.exists():
        print("[ERROR] PDF file not found.")
        sys.exit(1)

    metadata = extract_metadata(pdf_path)

    display_metadata(metadata)

    if args.output:
        save_json(metadata, args.output)


if __name__ == "__main__":
    main()