# Swiggy Annual Report RAG Question Answering System

## Overview

This project implements a Retrieval-Augmented Generation (RAG) based AI
system that answers questions about the **Swiggy Annual Report (FY
2023--2024)**.

The system processes the PDF report, generates embeddings for text
chunks, stores them in a FAISS vector database, retrieves relevant
context, and uses a Large Language Model via the **Groq API** to
generate accurate answers grounded in the document.

The system is designed to **avoid hallucination** by strictly generating
answers based only on the retrieved context from the report.

------------------------------------------------------------------------

## Dataset

Document: Swiggy Annual Report FY 2023--2024\
Format: PDF\
Source: Public company document

Example information in the report includes financial metrics such as
Swiggy reporting **net sales of ₹63,723 million for FY2024**.

Source Website: https://www.swiggy.com

------------------------------------------------------------------------

## System Architecture

PDF Document\
→ Document Loader (PyPDFLoader)\
→ Text Chunking\
→ Embedding Generation (SentenceTransformers)\
→ Vector Store (FAISS)\
→ Semantic Retriever\
→ Groq LLM (Llama3)\
→ Final Answer with Supporting Context

------------------------------------------------------------------------

## Technology Stack

Programming Language: Python\
Framework: LangChain\
Embeddings: SentenceTransformers (local)\
Vector Database: FAISS\
LLM Provider: Groq (Llama3 model)\
UI Framework: Streamlit

------------------------------------------------------------------------

## Features

-   Retrieval-Augmented Generation (RAG)
-   Semantic search over Swiggy Annual Report
-   Local embedding generation
-   FAISS vector database for efficient retrieval
-   Context-grounded answers
-   Streamlit interactive UI
-   Source page references
-   Reduced hallucination through prompt constraints

------------------------------------------------------------------------

## Project Structure

    swiggy_rag_app
    │
    ├── data
    │   └── swiggy_annual_report.pdf
    │
    ├── vectorstore
    │
    ├── src
    │   ├── load_pdf.py
    │   ├── chunking.py
    │   ├── embedding_store.py
    │   ├── retriever.py
    │   └── rag_pipeline.py
    │
    ├── app.py
    ├── streamlit_app.py
    ├── requirements.txt
    └── README.md

------------------------------------------------------------------------

## Installation

### Clone the Repository

    git clone <repository_link>
    cd swiggy_rag_app

### Create Virtual Environment

    python -m venv rag_env

Activate environment

Windows:

    rag_env\Scripts\activate

Mac/Linux:

    source rag_env/bin/activate

### Install Dependencies

    pip install langchain
    pip install langchain-community
    pip install sentence-transformers
    pip install faiss-cpu
    pip install pypdf
    pip install streamlit
    pip install python-dotenv
    pip install groq

------------------------------------------------------------------------

## Groq API Setup

1.  Create an account at: https://console.groq.com

2.  Generate a free API key.

3.  Create a `.env` file in the project root:

```{=html}
<!-- -->
```
    GROQ_API_KEY=your_api_key_here

------------------------------------------------------------------------

## Build Vector Database

Run the following command once to generate embeddings and create the
FAISS index:

    python src/embedding_store.py

------------------------------------------------------------------------

## Running the Application

### Run CLI version

    python app.py

### Run Streamlit UI

    streamlit run streamlit_app.py

Open the browser at:

    http://localhost:8501

------------------------------------------------------------------------

## Example Questions

-   What was Swiggy's revenue in FY2024?
-   Who is the CEO of Swiggy?
-   What services does Swiggy provide?
-   What is Instamart?
-   What subsidiaries does Swiggy own?

------------------------------------------------------------------------

## Sample Output

Question: What was Swiggy's revenue in FY2024?

Answer: Swiggy reported net sales of ₹63,723 million for the financial
year ended March 31, 2024.

Source: Swiggy Annual Report 2023--2024, Page 5

------------------------------------------------------------------------

## Hallucination Prevention

The system prevents hallucination by: - retrieving relevant document
chunks - grounding answers in the retrieved context - enforcing prompt
constraints that prohibit external knowledge - returning "information
not available in the report" when context is missing

------------------------------------------------------------------------
