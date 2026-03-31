# AI Drive Sync RAG Chatbot (Qdrant + Groq)

## What this project does

This project is an AI-powered chatbot that can **answer questions based on your own documents**.

You upload files (PDF, DOCX, TXT) to Google Drive, and the system:

* automatically reads them
* converts them into embeddings
* stores them in a vector database
* and lets you query them using an LLM

It also keeps everything in sync — if you add, update, or delete files in Drive, the system reflects those changes automatically.

---

## How it works (simple flow)

```id="flow1"
Google Drive → Sync → Process → Qdrant → Query → Groq → Answer
```

### Step-by-step:

1. Fetch files from Google Drive
2. Detect:

   * new files
   * modified files
   * deleted files
3. Extract text from documents
4. Split text into smaller chunks
5. Convert chunks into embeddings
6. Store them in Qdrant
7. When you ask a question:

   * find relevant chunks
   * send them to the LLM
   * generate an answer

---

##  Key Features

* Auto-sync with Google Drive
* Detects deleted files (keeps DB clean)
* Semantic search using embeddings
* RAG-based question answering
* Clean modular agent-based design

---

##  Example

**Input:**

```id="ex1"
What is a queue?
```

**Output:**

```id="ex2"
A queue is a data structure that follows FIFO (First In First Out).
```

---

##  Project Structure

```id="struct1"
app/
 ├── agents/        # core logic (drive, sync, query, etc.)
 ├── utils/
 ├── config.py
 ├── qdrant_client.py

scripts/
 ├── run_sync.py
 ├── run_query.py

main.py
```

---

##  Tech Stack

* Python
* Qdrant (vector database)
* Google Drive API
* Sentence Transformers
* Groq LLM

---

## Setup

1. Clone the repo
2. Install dependencies:

```bash id="setup1"
pip install -r requirements.txt
```

3. Add your config:

Create `.env`:

```env id="setup2"
QDRANT_URL=
QDRANT_API_KEY=
COLLECTION_NAME=

GROQ_API_KEY=
GOOGLE_DRIVE_FOLDER_ID=
```

4. Add your `service_account.json` (Google Cloud)

---

##  Run the project

```bash id="run1"
python main.py
```

---

##  What makes this interesting

This is not just a basic chatbot.

It behaves like a **self-updating knowledge system**:

* You update files in Drive
* The system automatically updates embeddings
* Your chatbot always stays up-to-date

---

##  Future Improvements

* Hybrid search (keyword + vector)
* Real-time sync using webhooks
* Web UI (Streamlit)
* API layer (FastAPI)

---

##  License

MIT
