# HR Policy Assistant – AI-Powered RAG Application

An intelligent HR Policy Assistant built using **Retrieval-Augmented Generation (RAG), LangChain, FAISS, Groq LLM and Streamlit**. The application allows employees to ask questions about company HR policies and receive relevant answers grounded in the uploaded policy document.

## Project Overview

Employees often need to refer to lengthy HR policy documents to understand information about annual leave, sick leave, probation periods, work-from-home policies, notice periods and other company guidelines.

Searching through these documents manually can be time-consuming.

The HR Policy Assistant addresses this problem by providing a conversational interface where users can ask questions in natural language and retrieve relevant information from HR policy documents.

Instead of relying only on the LLM's general knowledge, the application uses a RAG architecture to retrieve relevant document content before generating an answer.

## Business Problem

Traditional HR policy documents present several challenges:

- Employees spend time searching through lengthy documents.
- Finding specific policy information can be difficult.
- Employees may misunderstand or overlook important policy details.
- HR teams repeatedly answer similar policy-related questions.

### Proposed Solution

Developed an AI-powered assistant that:

- Processes company HR policy documents.
- Converts document content into searchable vector embeddings.
- Retrieves relevant information based on user questions.
- Uses an LLM to generate contextual answers.
- Provides an interactive chat interface through Streamlit.

## System Architecture

The application follows a Retrieval-Augmented Generation (RAG) workflow.

```text
             HR Policy Document
                     |
                     v
              Document Loader
                     |
                     v
                Text Splitter
                     |
                     v
              Document Chunks
                     |
                     v
             Jina Embeddings
                     |
                     v
              FAISS Vector Store
                     |
                     v
              Retriever (Top-K)
                     |
                     v
              Search Tool
                     |
                     v
User Question ---> LangChain Agent
                     |
                     v
                 Groq LLM
                     |
                     v
              Contextual Answer
                     |
                     v
              Streamlit Interface
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| LangChain | RAG pipeline and agent orchestration |
| Groq | LLM inference |
| Jina AI | Text embedding generation |
| FAISS | Vector storage and similarity search |
| Streamlit | Interactive web application |
| Python-dotenv | Environment variable management |
| Jupyter Notebook | Development and testing |

## Project Structure

```text
HR_policy_assistant/
│
├── DATA/
│   ├── HR_policy.txt
│   └── faiss_index/
│
├── hr_assistant/
│   ├── __init__.py
│   ├── agent.py
│   ├── config.py
│   ├── document_loader.py
│   ├── embeddings.py
│   ├── llm.py
│   ├── pipeline.py
│   ├── splitter.py
│   ├── tools.py
│   └── vector_store.py
│
├── app.py
├── main.py
├── RAG.ipynb
├── rag.py
├── requirements.txt
├── pyproject.toml
├── .gitignore
└── README.md
```

## How the Application Works

### 1. Document Loading

The application loads the HR policy document using a document loader.

The document contains company policy information such as:

- Annual and paid leave.
- Sick leave.
- Public holidays.
- Probation periods.
- Work-from-home policies.
- Notice periods and other HR guidelines.

### 2. Text Splitting

Large documents are divided into smaller chunks to improve retrieval.

Current configuration:

- Chunk size: 500 characters.
- Chunk overlap: 50 characters.

Chunk overlap helps preserve contextual information between consecutive chunks.

### 3. Embedding Generation

The document chunks are converted into numerical vector representations using Jina AI embeddings.

These embeddings capture semantic information and allow the application to retrieve content based on the meaning of a question rather than relying only on exact keyword matching.

### 4. Vector Storage Using FAISS

FAISS stores the document embeddings and enables similarity-based retrieval.

The application also supports saving and reusing the locally stored vector index to avoid rebuilding it every time.

### 5. Retrieval

When a user asks a question:

1. The question is passed to the retriever.
2. FAISS searches for semantically similar document chunks.
3. The most relevant results are retrieved.
4. The retrieved content is passed to the search tool.

Configured retrieval count: Top 3 results.

### 6. AI Agent and LLM Integration

LangChain's agent functionality connects the LLM with the HR policy search tool.

The agent uses the retrieved policy information to generate an answer.

The system prompt instructs the assistant to use the HR policy search tool for policy-related questions and respond honestly when information cannot be found.

### 7. Streamlit Interface

Streamlit provides a conversational interface where employees can:

- Enter HR-related questions.
- View generated answers.
- Continue conversations.
- Interact with the HR assistant through a web application.

## Installation and Setup

### Prerequisites

- Python 3.12 or above.
- Git.
- Groq API key.
- Jina AI API key.

### Step 1: Clone the Repository

```bash
git clone https://github.com/pushpendrakona-sys/HR_policy_assistant.git
```

```bash
cd HR_policy_assistant
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Create a `.env` file in the project root directory.

Add your API credentials:

```env
GROQ_API_KEY=your_groq_api_key
JINA_API_KEY=your_jina_api_key
```

Never commit your `.env` file or expose API credentials publicly.

### Step 5: Run the Application

Start the Streamlit application:

```bash
python -m streamlit run app.py
```

The application will open in your browser, usually at:

```text
http://localhost:8501
```

## Example Questions

Users can ask questions such as:

| Question | Expected information |
|---|---|
| How many paid annual leave days are allowed? | Annual leave entitlement |
| How many sick leaves are available per year? | Sick leave policy |
| What is the probation period? | Probation duration |
| Can employees work from home every day? | Work-from-home guidelines |
| What is the notice period during probation? | Probation notice policy |

*Answers depend on the actual contents of the loaded HR policy document.*

## Key Features

- Document-based question answering.
- Retrieval-Augmented Generation (RAG).
- Semantic search using embeddings.
- FAISS-based vector retrieval.
- LangChain agent and tool integration.
- Groq LLM integration.
- Persistent local vector index.
- Interactive Streamlit chat interface.
- Environment-based API key management.

## Future Enhancements

The following improvements can make the application more production-ready:

1. **Multi-document support:** Allow uploading and searching multiple HR policy documents.
2. **Source citations:** Display the original document sections used to generate each answer.
3. **Improved retrieval:** Implement metadata filtering and reranking to improve retrieval accuracy.
4. **Conversation memory:** Improve follow-up question handling and contextual conversations.
5. **Document upload:** Allow HR administrators to upload and update policy documents.
6. **Cloud deployment:** Deploy the application using Streamlit Community Cloud.
7. **Authentication:** Introduce employee authentication and access control.
8. **Evaluation:** Measure retrieval relevance, answer accuracy and hallucination rates.

## Security Considerations

- API credentials are stored in environment variables.
- Sensitive HR documents should not be exposed in public repositories.
- Access to confidential company policies should be restricted.
- The application should avoid generating unsupported policy information.

## Author

**Kona Pushpendra Kumar**

- GitHub: https://github.com/pushpendrakona-sys
- LinkedIn: https://www.linkedin.com/in/kona-pushpendrakumar/

---

*An AI-powered HR knowledge assistant demonstrating practical implementation of RAG, semantic search, vector databases, LLM integration and conversational AI.*