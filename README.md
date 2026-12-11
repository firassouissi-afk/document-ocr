# Document OCR

Preprocesses an image for OCR with OpenCV and Tesseract, then exports recognized text to TXT or CSV.

## Features

- Grayscale, threshold, and deskew preprocessing
- Tesseract OCR
- TXT and single-row CSV export

## Tech stack

Python 3.10+, OpenCV, and pytesseract.

## Installation

```console
python -m pip install -r requirements.txt
```

Install the Tesseract OCR system executable separately and ensure `tesseract` is on `PATH`. On Windows, install the official UB Mannheim build.

## Usage

```console
python main.py scan.png result.txt
python main.py scan.png result.csv
```

## How it works

OpenCV converts the input to grayscale, applies Otsu thresholding, and corrects small skew angles. pytesseract sends the processed image to the local Tesseract executable.

## Project structure

```text
main.py
tests/
```

## Running the tests

```console
python -m pytest
```

## Possible improvements

- Add page segmentation options and language selection
- Add batch folder processing and confidence scores

## License (MIT)

See [LICENSE](LICENSE).
