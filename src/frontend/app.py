import streamlit as st
import requests
import os

BACKEND_URL = "http://127.0.0.1:8000"

# ── Page Config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="NB2PDF AI Agent",
    page_icon="📓",
    layout="centered"
)

# ── Header ───────────────────────────────────────────────────────────────────
st.title("📓 Notebook to PDF — AI Agent")
st.markdown("Upload any Jupyter Notebook `.ipynb` file and get a **professionally formatted PDF** instantly.")
st.divider()

# ── File Upload ───────────────────────────────────────────────────────────────
uploaded_file = st.file_uploader("Choose a .ipynb file", type=["ipynb"])

if uploaded_file is not None:
    st.success(f"✅ File uploaded: `{uploaded_file.name}`")

    if st.button("🚀 Generate PDF"):
        with st.spinner("Agent is processing your notebook..."):
            try:
                # Send to FastAPI backend
                response = requests.post(
                    f"{BACKEND_URL}/convert",
                    files={"file": (uploaded_file.name, uploaded_file, "application/octet-stream")}
                )

                if response.status_code == 200:
                    data = response.json()

                    st.success("🎉 PDF Generated Successfully!")
                    st.divider()

                    # ── Stats ─────────────────────────────────────────────
                    col1, col2, col3 = st.columns(3)
                    col1.metric("Total Cells", data["total_cells"])
                    col2.metric("Markdown Cells", data["markdown_cells"])
                    col3.metric("Code Cells", data["code_cells"])

                    st.divider()

                    # ── Download Button ───────────────────────────────────
                    filename = data["filename"]
                    download_response = requests.get(
                        f"{BACKEND_URL}/download/{filename}"
                    )

                    if download_response.status_code == 200:
                        st.download_button(
                            label="📥 Download PDF",
                            data=download_response.content,
                            file_name=filename,
                            mime="application/pdf"
                        )
                    else:
                        st.error("Could not fetch PDF for download.")

                else:
                    st.error(f"❌ Error: {response.json().get('detail', 'Unknown error')}")

            except requests.exceptions.ConnectionError:
                st.error("❌ Cannot connect to backend. Make sure FastAPI is running on port 8000.")

# ── Footer ────────────────────────────────────────────────────────────────────
st.divider()
st.caption("NB2PDF AI Agent — Built with FastAPI + Streamlit")