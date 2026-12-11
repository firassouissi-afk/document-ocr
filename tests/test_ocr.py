"""Tests for OCR output normalization and export."""

import csv

from main import export_text, normalize_text


def test_normalize_text_collapses_spacing():
    """Repeated whitespace is reduced and empty lines removed."""
    assert normalize_text("  hello   world \n\n second  line ") == "hello world\nsecond line"


def test_csv_export_writes_recognized_text(tmp_path):
    """CSV output contains one field with normalized OCR text."""
    output = tmp_path / "out.csv"
    export_text("recognized", output)
    with output.open(newline="", encoding="utf-8") as source:
        assert list(csv.reader(source)) == [["recognized"]]
