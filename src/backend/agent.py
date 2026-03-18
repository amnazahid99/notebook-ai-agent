import os
from src.backend.notebook_parser import load_notebook, extract_cells
from src.backend.pdf_generator import generate_pdf

def run_agent(notebook_path: str) -> dict:
    """
    Main agent function:
    1. Validates the file
    2. Parses the notebook
    3. Extracts cells
    4. Generates PDF
    5. Returns result info
    """

    # ── Step 1: Validate ────────────────────────────────────────────────────
    if not os.path.exists(notebook_path):
        return {
            "success": False,
            "error": f"File not found: {notebook_path}"
        }

    if not notebook_path.endswith(".ipynb"):
        return {
            "success": False,
            "error": "Invalid file type. Only .ipynb files are accepted."
        }

    # ── Step 2: Parse Notebook ──────────────────────────────────────────────
    try:
        notebook = load_notebook(notebook_path)
    except Exception as e:
        return {
            "success": False,
            "error": f"Failed to load notebook: {str(e)}"
        }

    # ── Step 3: Extract Cells ───────────────────────────────────────────────
    try:
        cells = extract_cells(notebook)
    except Exception as e:
        return {
            "success": False,
            "error": f"Failed to extract cells: {str(e)}"
        }

    # ── Step 4: Generate PDF ────────────────────────────────────────────────
    try:
        base_name = os.path.basename(notebook_path).replace(".ipynb", ".pdf")
        output_path = generate_pdf(cells, base_name)
    except Exception as e:
        return {
            "success": False,
            "error": f"Failed to generate PDF: {str(e)}"
        }

    # ── Step 5: Return Result ───────────────────────────────────────────────
    return {
        "success": True,
        "output_path": output_path,
        "total_cells": len(cells),
        "markdown_cells": sum(1 for c in cells if c["type"] == "markdown"),
        "code_cells": sum(1 for c in cells if c["type"] == "code"),
        "filename": base_name
    }