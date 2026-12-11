"""Preprocess an image and export its OCR text."""

from __future__ import annotations

import argparse
import csv
from pathlib import Path


def normalize_text(text: str) -> str:
    """Normalize OCR whitespace while preserving paragraph breaks."""
    lines = [" ".join(line.split()) for line in text.splitlines()]
    return "\n".join(line for line in lines if line)


def preprocess_image(path: Path):
    """Load, threshold, and deskew a document image."""
    import cv2
    import numpy as np

    image = cv2.imread(str(path))
    if image is None:
        raise ValueError(f"Could not read image: {path}")
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    _, binary = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    coordinates = np.column_stack(np.where(binary < 255))
    if len(coordinates) < 10:
        return binary
    angle = cv2.minAreaRect(coordinates)[-1]
    angle = -(90 + angle) if angle < -45 else -angle
    if abs(angle) < 0.1:
        return binary
    height, width = binary.shape
    matrix = cv2.getRotationMatrix2D((width / 2, height / 2), angle, 1.0)
    return cv2.warpAffine(
        binary, matrix, (width, height), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE
    )


def recognize(path: Path) -> str:
    """Run local Tesseract OCR on a preprocessed image."""
    import pytesseract

    return normalize_text(pytesseract.image_to_string(preprocess_image(path)))


def export_text(text: str, output: Path) -> None:
    """Write OCR text as TXT or one-cell CSV."""
    output.parent.mkdir(parents=True, exist_ok=True)
    if output.suffix.lower() == ".csv":
        with output.open("w", newline="", encoding="utf-8") as destination:
            csv.writer(destination).writerow([text])
    else:
        output.write_text(text + "\n", encoding="utf-8")


def main() -> None:
    """Run the OCR command-line interface."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        text = recognize(args.image)
        export_text(text, args.output)
        print(f"Text written to {args.output}")
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
