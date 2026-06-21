# PDF Metadata Extractor

A simple Python-based digital forensics tool that extracts metadata from PDF documents.

## Features

- Extract Author
- Extract Title
- Extract Subject
- Extract Creator
- Extract Producer
- Extract Creation Date
- Extract Modification Date
- Display Number of Pages
- Export Metadata to JSON

## Skills Demonstrated

- Digital Forensics
- Metadata Analysis
- PDF Parsing
- File Handling
- Python Development

## Installation

### Clone Repository

```bash
git clone https://github.com/dhillon65/pdf-metadata-extractor

cd pdf-metadata-extractor
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

## Project Structure

```text
pdf-metadata-extractor/
│
├── pdf_metadata_extractor.py
├── requirements.txt
├── README.md
├── sample_files/
│   └── sample.pdf
│
└── output/
    └── metadata.json
```

## Usage

### View Metadata

```bash
python pdf_metadata_extractor.py sample_files/sample.pdf
```

### Save Metadata to JSON

```bash
python pdf_metadata_extractor.py sample_files/sample.pdf -o output/metadata.json
```

## Example Output

```text
========== PDF METADATA ==========

File Name: sample.pdf
Pages: 5
Author: John Doe
Title: Investigation Report
Subject: Metadata Analysis
Creator: Microsoft Word
Producer: Adobe PDF Library
Creation Date: D:20250615123000
Modification Date: D:20250616100000

==================================
```

## Example JSON Output

```json
{
    "File Name": "sample.pdf",
    "Pages": 5,
    "Author": "John Doe",
    "Title": "Investigation Report",
    "Subject": "Metadata Analysis",
    "Creator": "Microsoft Word",
    "Producer": "Adobe PDF Library",
    "Creation Date": "D:20250615123000",
    "Modification Date": "D:20250616100000"
}
```

## Future Improvements

- Batch PDF Analysis
- SHA256 Hash Generation
- Metadata Timeline Creation
- CSV Export
- HTML Report Generation
- Metadata Comparison Between PDFs

## License

MIT License