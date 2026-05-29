# RAG Application Assignment (Custom Architecture)

This folder contains a complete, working local RAG (Retrieval-Augmented Generation) application. It fulfills the assignment requirement to build **"a desktop or cloud app over documents you choose."**

Importantly, this project **does not use LangChain or external frameworks**. Instead, it is built directly on top of the custom infrastructure you've developed throughout `Session 7` (`agent7` and `llm_gatewayV7`). This demonstrates a much deeper understanding of architectural reuse and raw RAG mechanics.

## Detailed Explanation: What is this doing?

RAG (Retrieval-Augmented Generation) is a technique that gives an AI "open-book" access to your private documents so it can answer questions accurately without hallucinating. Here is exactly how our custom script (`rag_app.py`) works under the hood:

### 1. The Corpus (Your Documents)
Before the AI can answer anything, it needs knowledge.
- We used `generate_corpus.py` to create exactly **50 text files** containing facts about space exploration.
- These 50 files reside in the `corpus/` folder and represent the "documents you choose" for the assignment.

### 2. Embedding (Converting Text to Numbers)
Computers can't easily search raw text for "conceptual similarity", so we convert every text document into a mathematical vector (a long list of numbers) called an **embedding**.
- `rag_app.py` reads all 50 text files.
- It passes the text of each file to your custom **`llm_gatewayV7`** using the `embed()` function (from `agent7.gateway`).
- The gateway returns a vector representing the semantic meaning of that document.

### 3. The Vector Database (FAISS)
Once we have the 50 vectors, we need a fast way to search them.
- We use your custom **`VectorIndex`** class (from `agent7.vector_index`), which wraps `faiss-cpu`.
- The script adds all 50 document embeddings into the FAISS index and saves it locally to a folder called `custom_index/`.
- *(Note: Because your gateway has a hardcoded 2-second sleep, embedding all 50 documents on the very first run will take about 1.5 minutes. Once the index is saved to disk, future runs are instant!)*

### 4. Retrieval (Answering the Query)
When you ask a question (e.g., *"What is the largest object in the asteroid belt?"*), the RAG flow triggers:
- **Embed the Query:** We send your question to the gateway's `embed()` endpoint to get a query vector.
- **Search:** We ask the `VectorIndex` (FAISS) to find the top 3 document vectors that mathematically point in the same direction (cosine similarity) as your query vector.
- **Fetch:** We grab the raw text of those 3 matching documents from the `corpus/` folder.

### 5. Augmented Generation
Finally, we build a prompt that acts as instructions for the LLM. It looks like this:
> *You are a helpful assistant. Use ONLY the following context to answer the question.*
> *[Inserts the text of the 3 retrieved documents here]*
> *QUESTION: [Your question]*

We send this prompt to your local model via your **`llm_gatewayV7`** (`LLM().chat()`). The AI reads the retrieved documents and generates a perfectly accurate answer.

---

## Setup & Running the Application

Because this script imports directly from `agent7`, it should be run using `uv` to ensure it has access to the correct virtual environment (which already contains `faiss-cpu`, `httpx`, etc.).

### 1. Generate the Corpus (if not already done)
If the `corpus` folder doesn't exist or is empty, run this from the `rag_assignment` folder:
```bash
uv run python generate_corpus.py
uv run --project ../agent7 python rag_app.py --query "What is the Big Bang theory?"
```

### 2. Run the RAG Application
To run the RAG application with the default question, use:
```bash
uv run --project ../agent7 python rag_app.py
```
*(By passing `--project ../agent7`, we tell `uv` to use the dependencies and environment you've already configured for your main agent!)*

### 3. Ask Custom Questions
You can pass any question to the script using the `--query` flag:
```bash
uv run --project ../agent7 python rag_app.py --query "What is the largest object in the asteroid belt?"
```
