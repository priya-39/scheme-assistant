# Government Scheme Assistant

An AI-powered **Retrieval-Augmented Generation (RAG)** application that helps users find and understand information about Indian Government Schemes using official PDF documents.

The application uses multilingual semantic search to retrieve relevant information from government scheme documents and Google's Gemini model to generate context-based answers in English and Hindi.

## Project Overview

The Government Scheme Assistant allows users to ask questions about government schemes in natural language. It searches through a collection of government scheme PDFs, retrieves relevant text passages, and uses them as context for answer generation.

The application also displays source information, including the PDF filename, scheme name, and page number, to help users trace the retrieved information.

## Key Features

- **PDF Text Extraction:** Extracts text from government scheme PDF documents using PyMuPDF.
- **Text Chunking:** Splits extracted documents into smaller overlapping text chunks for efficient retrieval.
- **Multilingual Semantic Search:** Uses Sentence Transformers to retrieve relevant passages from English and Hindi queries.
- **FAISS Vector Indexing:** Creates and searches a FAISS index using sentence embeddings.
- **Context-Based Answer Generation:** Uses Google Gemini to generate answers based only on retrieved document context.
- **Source Attribution:** Displays source PDF filenames, scheme names, and page numbers.
- **Relevance Filtering:** Uses a similarity threshold to reject questions when relevant information cannot be found.
- **Interactive Web Interface:** Provides a Streamlit interface for submitting questions and viewing results.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core application development |
| PyMuPDF | PDF text extraction |
| Sentence Transformers | Multilingual text embeddings |
| FAISS | Vector indexing and similarity search |
| Google Gemini API | Context-based answer generation |
| Streamlit | Interactive web application |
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
│   ├── pdfs/                 # Government scheme PDF documents
│   ├── processed/
│   │   ├── chunks.json       # Extracted and chunked text
│   │   └── faiss.index       # FAISS vector index
│   └── sources.csv           # PDF metadata
│
├── src/
│   ├── ingest.py             # PDF extraction and chunking
│   ├── retrieve.py           # Embedding and FAISS retrieval
│   ├── generate.py           # Gemini answer generation
│   ├── app.py                # Command-line application
│   └── streamlit_app.py      # Streamlit web interface
│
├── eval/
│   ├── test_questions.txt    # Evaluation questions
│   └── results.md            # Retrieval evaluation results
│
├── .env                      # API key (not committed)
├── .gitignore
├── README.md
└── check_chunks.py           # Retrieval debugging utility
```

## How It Works

The application follows a Retrieval-Augmented Generation (RAG) pipeline:

1. **Document Ingestion:** Government scheme PDFs are loaded and their text is extracted.
2. **Text Chunking:** Extracted text is divided into smaller overlapping chunks.
3. **Embedding Generation:** Sentence Transformers converts the chunks into numerical vector representations.
4. **Vector Indexing:** FAISS stores the embeddings for efficient similarity search.
5. **Information Retrieval:** A user's question is converted into an embedding and compared with indexed document chunks.
6. **Relevance Filtering:** Retrieved results are checked against a similarity threshold.
7. **Answer Generation:** Relevant context is passed to Gemini to generate an answer.
8. **Source Display:** The application displays the retrieved document sources.

## Installation and Setup

Clone the repository:

```bash
git clone https://github.com/priya-39/scheme-assistant.git
cd scheme-assistant
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Linux/macOS:**

```bash
source .venv/bin/activate
```

Install the required packages:

```bash
pip install pymupdf sentence-transformers faiss-cpu streamlit google-generativeai python-dotenv
```

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Do not upload your `.env` file or expose your API key publicly.

## Running the Application

Start the Streamlit web interface:

```bash
streamlit run src/streamlit_app.py
```

Alternatively, run the command-line application:

```bash
python src/app.py
```

## Evaluation Results

The retrieval system was evaluated using 10 test questions in English and Hindi, covering relevant government schemes as well as unrelated questions.

| Evaluation Metric | Result |
|---|---:|
| Relevant questions tested | 8 |
| Correct scheme retrieved in Top 3 | 8/8 |
| Answer-bearing passage retrieved in Top 3 (initial evaluation) | 6/8 |
| Unrelated questions rejected | 2/2 |

Additional targeted retrieval tests improved the results for:
- Sukanya Samriddhi Yojana Hindi query: exact opening-age passage retrieved at Rank 1.
- PM-JAY English query: exact benefits passage retrieved at Rank 1, with a similarity score of 0.8553 in the targeted test.

These results measure retrieval performance, not the accuracy of Gemini-generated answers.

## Limitations and Future Improvements

- Improve retrieval for complex and differently phrased Hindi queries.
- Evaluate answer generation with a larger set of questions.
- Improve handling of API quota limits and request timeouts.
- Migrate to the maintained Google Gen AI Python SDK.
- Add more government scheme documents and expand evaluation coverage.
- Improve source presentation and user interface design.

## Project Status

The core Government Scheme Assistant has been implemented, including PDF ingestion, multilingual semantic retrieval, FAISS vector indexing, Gemini-based answer generation, and a Streamlit web interface.

The application has been tested with English and Hindi queries across multiple government schemes. Retrieval evaluation and source attribution have been completed for the current document collection.

Known limitations include Gemini API quota restrictions and occasional request timeouts. Further improvements can focus on retrieval accuracy, answer evaluation, and API reliability.