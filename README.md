# Government Scheme Assistant

An AI-powered **Retrieval-Augmented Generation (RAG)** application that helps users find and understand information about Indian Government Schemes using official PDF documents.

The application combines multilingual semantic search with Google's Gemini API to generate context-based answers in English and Hindi, with source attribution.

## Live Application

**Try the application:** https://indian-scheme-assistant.streamlit.app

## Application Demo

The following screenshot shows an example of the assistant answering a Hindi question about PM-KISAN.

![Government Scheme Assistant Demo](assets/app-demo.png)

Try the live application: https://indian-scheme-assistant.streamlit.app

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


## Evaluation Summary

The system was evaluated using manually prepared English and Hindi questions covering multiple government schemes.
### Retrieval Evaluation

| Evaluation Metric | Result |
|---|---:|
| Relevant questions tested | 8 |
| Correct scheme retrieved in Top 3 | 8/8 |
| Exact answer-bearing passage retrieved in Top 3 | 6/8 |
| Unrelated questions rejected | 2/2 |

### End-to-End Application Testing

| Test Case | Result |
|---|---|
| PM-JAY (English) | Passed |
| Sukanya Samriddhi (Hindi) | Passed |
| PM-KISAN (Hindi) | Passed |
| PMAY Urban 2.0 (English) | Passed |
| Unrelated question rejection | Passed |

Four relevant end-to-end questions were answered successfully, and one unrelated question was correctly rejected.

Additional Hindi retrieval testing retrieved the correct scheme within the Top 3 for all five tested questions.

**Note:** These results represent small functional test sets, not statistically representative accuracy measurements. Correct scheme retrieval does not necessarily mean the exact answer-bearing passage is ranked first.


## Limitations

- **Limited Document Collection:** The assistant currently uses nine government scheme PDF documents. It cannot answer questions about schemes or topics outside these documents.
- **Query Wording Sensitivity:** Retrieval performance can vary depending on how a question is phrased. Some questions may require clearer or more specific wording.
- **Passage Ranking:** The correct scheme may be retrieved without the exact answer-bearing passage appearing at the highest rank.
- **PDF Text Extraction:** The current pipeline extracts text from PDFs using PyMuPDF. Scanned documents without an embedded text layer may require OCR support.
- **API Dependency:** Answer generation depends on the Gemini API. Request timeouts, service availability and free-tier quota limits may affect response generation.
- **Document Freshness:** Answers depend on the versions of source documents included in the collection. Updated government guidelines may not be reflected until the documents are refreshed.
- **Evaluation Scope:** Current evaluation uses a small manually prepared question set and does not establish production-level accuracy.

## Future Improvements

- **Improved Retrieval:** Experiment with reranking techniques to improve the ranking of answer-bearing passages.
- **Hindi Query Processing:** Explore Hindi text normalization and preprocessing to improve multilingual retrieval.
- **Expanded Document Collection:** Include more official government scheme documents and updated guidelines.
- **Advanced Chunking:** Experiment with paragraph-based and semantic chunking strategies to preserve contextual information.
- **Comprehensive Evaluation:** Expand the test dataset and evaluate retrieval using metrics such as Precision@K, Recall@K and MRR.
- **Error Handling:** Improve handling of Gemini API timeouts, quota limits and service availability.
- **OCR Support:** Integrate OCR to extract text from scanned government documents.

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


## Source Documents

The assistant currently uses nine PDF documents covering the following government schemes:

| PDF Document | Scheme |
|---|---|
| `2022051067.pdf` | Ayushman Bharat PM-JAY |
| `2022051092.pdf` | Ayushman Bharat PM-JAY |
| `doc2023828246001.pdf` | Pradhan Mantri Jan Dhan Yojana |
| `English.pdf` | Pradhan Mantri Jan Dhan Yojana |
| `English_Svanidhi.pdf` | PM SVANidhi |
| `Operational-Guidelines-of-PMAY-U-2.pdf` | PMAY Urban 2.0 |
| `PMAY Eng.pdf` | PMAY |
| `RevisedPM-KISANOperationalGuidelines(English).pdf` | PM-KISAN |
| `SukanyaSamriddhiAccountSchemeRule.pdf` | Sukanya Samriddhi Yojana |

### Source Metadata

The `data/sources.csv` file maintains metadata associated with each PDF.

It contains the following fields:

- `filename`: PDF filename.
- `scheme`: Government scheme name.
- `category`: Document category.
- `year`: Publication year, where available.
- `url`: Original document URL, where available.

This metadata helps associate extracted PDF content with its corresponding scheme and source document.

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


## System Architecture

```mermaid
flowchart TD
    A[Government Scheme PDFs] --> B[PDF Text Extraction]
    B --> C[Text Chunking]
    C --> D[Sentence Transformer]
    D --> E[FAISS Vector Index]

    F[User Question] --> G[Query Embedding]
    G --> H[FAISS Similarity Search]
    E --> H

    H --> I[Top-K Retrieved Chunks]
    I --> J{Similarity Score >= 0.45?}

    J -->|No| K[Information Not Found Response]
    J -->|Yes| L[Retrieved Context]
    L --> M[Google Gemini API]
    M --> N[Generated Answer]
    L --> O[Source Information]
    N --> P[Streamlit Interface]
    O --> P
    K --> P
```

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
python src/app.py
```


## Disclaimer

This application is an independent academic and informational project. It is not affiliated with, authorized by, or endorsed by the Government of India or any government department.

The information provided is based on the PDF documents included in the project. Users should verify scheme eligibility, benefits, application procedures and the latest guidelines through official government portals before making decisions.

This application does not provide official government advice or guarantee the accuracy or completeness of generated responses.
