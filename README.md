# Government Scheme Assistant

An AI-powered **Retrieval-Augmented Generation (RAG)** application that helps users find and understand information about Indian Government Schemes using official PDF documents.

The application combines multilingual semantic search with Google's Gemini API to generate context-based answers in English and Hindi, with source attribution.

## Live Application

**Try the application:** https://indian-scheme-assistant.streamlit.app

## Project Overview

The Government Scheme Assistant allows users to ask questions about government schemes in natural language. It searches a collection of government scheme PDFs, retrieves relevant text passages, and uses them as context for answer generation.

The application displays source information, including PDF filename, scheme name, and page number, helping users trace the retrieved information.

## Key Features

- **PDF Text Extraction:** Extracts text from government scheme PDFs using PyMuPDF.
- **Text Chunking:** Splits extracted documents into smaller overlapping chunks.
- **Multilingual Semantic Search:** Supports English and Hindi queries using Sentence Transformers.
- **FAISS Vector Indexing:** Enables efficient similarity-based retrieval.
- **Context-Based Answer Generation:** Uses Google Gemini through the Google Gen AI SDK.
- **Source Attribution:** Displays source PDF filenames, scheme names, and page numbers.
- **Relevance Filtering:** Rejects unrelated questions using a similarity threshold.
- **Interactive Web Interface:** Provides a Streamlit application for asking questions and viewing answers.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application development |
| PyMuPDF | PDF text extraction |
| Sentence Transformers | Multilingual embeddings |
| FAISS | Vector indexing and similarity search |
| Google Gen AI SDK | Gemini API integration |
| Streamlit | Web application |
| python-dotenv | Environment variable management |

## Retrieval Configuration

| Parameter | Configuration |
|---|---|
| Embedding Model | paraphrase-multilingual-MiniLM-L12-v2 |
| Chunk Size | 300 |
| Chunk Overlap | 75 |
| Total Indexed Chunks | 2,244 |
| Retrieval Top-K | 5 |
| Similarity Threshold | 0.45 |
| Vector Index | FAISS |

## Project Structure

```text
scheme-assistant/
│
├── data/
│   ├── pdfs/                  # Government scheme PDF documents
│   ├── processed/             # Generated chunks and FAISS index
│   └── sources.csv            # PDF and scheme metadata
│
├── src/
│   ├── app.py                 # Command-line application
│   ├── evaluate.py            # Retrieval evaluation
│   ├── generate.py            # Gemini answer generation
│   ├── ingest.py              # PDF extraction and chunking
│   ├── retrieve.py            # Embedding and FAISS retrieval
│   └── streamlit_app.py       # Streamlit web interface
│
├── eval/
│   ├── test_questions.txt     # Evaluation questions
│   └── results.md             # Evaluation report
│
├── check_chunks.py            # Retrieval debugging utility
├── requirements.txt           # Project dependencies
├── .gitignore
└── README.md
```

*Note: `data/processed/` contains generated files. They are created locally or during deployment and are not committed to GitHub.*

## How It Works

The application follows a Retrieval-Augmented Generation (RAG) pipeline:

1. **Document Ingestion:** Government scheme PDFs are loaded and their text is extracted.
2. **Text Chunking:** Extracted text is divided into smaller overlapping chunks.
3. **Embedding Generation:** Sentence Transformers converts text chunks into numerical vectors.
4. **Vector Indexing:** FAISS stores embeddings for efficient similarity search.
5. **Information Retrieval:** The user's question is converted into an embedding and compared with indexed document chunks.
6. **Relevance Filtering:** Retrieved results are checked against a similarity threshold.
7. **Answer Generation:** Relevant context is passed to Gemini to generate an answer.
8. **Source Display:** Retrieved document sources are displayed alongside the answer.

## Installation and Setup

Clone the repository:

```bash
git clone https://github.com/priya-39/scheme-assistant.git
cd scheme-assistant
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment.

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Linux/macOS:**

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder with your own Gemini API key.

**Important:** Never upload your `.env` file or expose your API key publicly.

## Running the Application

Start the Streamlit application:

```bash
streamlit run src/streamlit_app.py
```

Alternatively, run the command-line application:

```bash
