import os
import sys
import argparse
from pathlib import Path

# Add agent7 to path so we can use its gateway and vector index
sys.path.append(os.path.abspath("../agent7"))
from gateway import ensure_gateway, embed, LLM
from vector_index import VectorIndex

def main():
    parser = argparse.ArgumentParser(description="Run the custom RAG application without LangChain.")
    parser.add_argument("--query", type=str, help="The question you want to ask the RAG app.", required=False)
    args = parser.parse_args()

    # Ensure the gateway is running
    print("Starting/checking llm_gatewayV7...")
    ensure_gateway()
    
    # Initialize the local Vector Index
    store_dir = Path("./custom_index")
    index = VectorIndex(store_dir)

    corpus_dir = Path("./corpus")
    if not corpus_dir.exists():
        print("Error: 'corpus' directory not found. Please run 'python3 generate_corpus.py' first.")
        return

    documents = list(corpus_dir.glob("**/*.txt"))
    if not documents:
        print("Error: No documents found in 'corpus'. Please run 'python3 generate_corpus.py' first.")
        return

    # If the index is empty, we need to build it
    if index.size == 0:
        print(f"Index is empty. Building index for {len(documents)} documents...")
        for doc_path in documents:
            doc_id = doc_path.name
            text = doc_path.read_text(encoding="utf-8").strip()
            
            # Use the gateway to embed the document
            # The gateway returns {provider, model, embedding, dim, latency_ms, ...}
            print(f"Embedding {doc_id}...")
            resp = embed(text, task_type="retrieval_document")
            embedding = resp["embedding"]
            
            # Add to index
            index.add(doc_id, embedding)
            
        index.persist()
        print("Finished building index.")
    else:
        print(f"Loaded existing index with {index.size} documents.")

    # Get the user's query
    query = args.query if args.query else "Who was the first woman in space and when did she fly?"
    print(f"\n--- Question --- \n{query}\n")

    # 1. Embed the query
    print("Embedding query...")
    query_resp = embed(query, task_type="retrieval_query")
    query_embedding = query_resp["embedding"]

    # 2. Search the vector index for the top 3 closest documents
    print("Searching vector index...")
    results = index.search(query_embedding, k=3)
    
    # 3. Retrieve the full text for those documents
    context_texts = []
    print("\n--- Sources Used ---")
    for i, (doc_id, score) in enumerate(results):
        doc_path = corpus_dir / doc_id
        text = doc_path.read_text(encoding="utf-8").strip()
        context_texts.append(f"Source: {doc_id}\nContent: {text}")
        print(f"Source {i+1}: {doc_id} (Score: {score:.4f})")

    combined_context = "\n\n".join(context_texts)

    # 4. Generate the answer using the LLM gateway
    print("\nGenerating answer with local LLM...")
    prompt = (
        f"You are a helpful assistant. Use ONLY the following context to answer the question.\n\n"
        f"CONTEXT:\n{combined_context}\n\n"
        f"QUESTION: {query}"
    )

    # Use the V7 LLM client
    llm = LLM()
    response = llm.chat(prompt=prompt)

    print("\n--- Answer ---")
    print(response["text"])

if __name__ == "__main__":
    main()
