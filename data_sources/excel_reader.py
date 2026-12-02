"""Reads test data from an Excel file (.xlsx)."""
from openpyxl import load_workbook
from config.settings import EXCEL_FILE


class ExcelReader:
    def __init__(self, file_path=EXCEL_FILE):
        self.file_path = file_path

    def get_row(self, sheet_name, key):
        """Return the row whose FIRST column equals `key`, as a dict."""
        sheet = load_workbook(self.file_path, read_only=True)[sheet_name]
        rows = list(sheet.iter_rows(values_only=True))
        headers = rows[0]
        for row in rows[1:]:
            if row[0] == key:
                return dict(zip(headers, row))
        raise KeyError(f"'{key}' not found in Excel sheet '{sheet_name}'")
