# 📓 Notebook to PDF AI Agent

An AI-powered agent that converts Jupyter Notebooks (`.ipynb`) into professionally formatted PDF reports using **FastAPI** backend and **Streamlit** frontend.

---

## ✨ Features

- Converts any `.ipynb` file to a polished PDF report
- Renders markdown cells with heading hierarchy (H1, H2, H3)
- Displays code cells with clean code-block styling
- Captures cell outputs — printed text, error tracebacks, and images
- Professional header/footer with page numbers on every page
- User-friendly Streamlit web interface for upload and download

---

## 📁 Project Structure
```
NOTEBOOK_AI_AGENT/
│
├── src/
│   ├── backend/
│   │   ├── agent.py
│   │   ├── notebook_parser.py
│   │   └── pdf_generator.py
│   │
│   ├── config/
│   │   └── settings.py
│   │
│   └── frontend/
│       └── app.py
│
├── outputs/
│   ├── 01_Traditional_DS_ML.pdf
│   └── 02_MLR_Project.pdf
│
├── temp_uploads/
├── nb2pdf_agent.py
├── pyproject.toml
├── uv.lock
├── .gitignore
├── notebook_ai_agent display.gif
└── README.md
```

---

## ⚙️ Requirements

- Python 3.11+
- uv (package manager)

---

## 🚀 Installation

**Step 1 — Create project folder and initialize uv:**
```bash
mkdir notebook_ai_agent
cd notebook_ai_agent
uv init
uv venv
```

**Step 2 — Activate virtual environment:**
```bash
# Windows CMD
.venv\Scripts\activate

# Windows PowerShell
.venv\Scripts\Activate.ps1

# macOS/Linux
source .venv/bin/activate
```

**Step 3 — Install dependencies:**
```bash
uv add reportlab markdown pygments pillow fastapi uvicorn streamlit python-multipart
```

---

## ▶️ Running the Application

Open **two terminals** in your project folder.

### Terminal 1 — Start FastAPI Backend

```bash
python -m uvicorn nb2pdf_agent:app --host 127.0.0.1 --port 8000 --reload
```
Backend runs at: `http://127.0.0.1:8000`

### Terminal 2 — Start Streamlit Frontend

```bash
streamlit run src/frontend/app.py
```
Frontend runs at: `http://localhost:8501`

---

## 🖥️ Usage

1. Open browser at `http://localhost:8501`
2. Upload any Jupyter Notebook `.ipynb` file
3. Click **🚀 Generate PDF**
4. View cell stats (total, markdown, code cells)
5. Click **📥 Download PDF** to save your report

---

## 🔌 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Health check |
| `/convert` | POST | Upload `.ipynb`, returns PDF metadata |
| `/download/{filename}` | GET | Download generated PDF |

---

## 🧪 Test with cURL
```bash
curl -X POST -F "file=@notebook.ipynb" http://127.0.0.1:8000/convert
```

---

## 🛠️ Configuration

Edit `src/config/settings.py` to customize:

| Setting | Description |
|---------|-------------|
| `OUTPUT_DIR` | Folder where PDFs are saved |
| `font_size_h1/h2/h3` | Heading font sizes |
| `font_size_body` | Body text font size |
| `font_size_code` | Code block font size |
| `margin` | Page margin in points |
| `FASTAPI_PORT` | Backend port (default 8000) |

---

## 📦 Dependencies

| Package | Purpose |
|---------|---------|
| `fastapi` | REST API backend |
| `uvicorn` | ASGI server |
| `streamlit` | Web frontend UI |
| `reportlab` | PDF generation |
| `pygments` | Code syntax styling |
| `markdown` | Markdown parsing |
| `pillow` | Image handling |

---

## 🎬 Demo

![NB2PDF AI Agent Demo](notebook_ai_agent%20display.gif)

---

## 👩‍💻 Built With

- [FastAPI](https://fastapi.tiangolo.com/)
- [Streamlit](https://streamlit.io/)
- [ReportLab](https://www.reportlab.com/)
- [uv](https://github.com/astral-sh/uv)