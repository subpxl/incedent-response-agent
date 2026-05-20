import numpy as np
import faiss
from sentence_transformers import SentenceTransformer
from openai import OpenAI



class SentenceIngestor:

    def __init__(
        self,
        model="nomic-embed-text",
        persist_dir="./vectordb"
    ):

        self.embeddings = OllamaEmbeddings(
            model=model,
            base_url="http://localhost:11434"
        )

        self.db = Chroma(
            persist_directory=persist_dir,
            embedding_function=self.embeddings
        )

    def split_sentences(self, text):
        sentences = re.split(r'(?<=[.!?])\s+', text)
        return [s.strip() for s in sentences if s.strip()]

    def ingest(self, text):

        sentences = self.split_sentences(text)

        docs = [
            Document(
                page_content=s,
                metadata={"type": "sentence"}
            )
            for s in sentences
        ]

        self.db.add_documents(docs)
        self.db.persist()

        return len(docs)



# get logs 
# load all functions like ttansformet llm  vectorstor etc
# injest data to vectorstoere

# get query and load into vectorstore to get top response 
# feed into llm with prompt to get a proper answer

logs = [
        "10:01 checkout-service latency increased significantly",
        "10:02 database connection timeout errors detected",
        "10:03 postgres connection pool exhausted",
        "10:04 checkout-service returned HTTP 500 errors",
        "10:05 deployment completed for checkout-service",
        "10:06 payment-service dependency failures observed"
    ]

def main():
    model = SentenceTransformer("all-MiniLM-L6-v2")
    embeddings = model.encode(logs)

    # Build FAISS index
    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(np.array(embeddings, dtype="float32"))

    # Query
    query = "Why did checkout-service fail?"
    query_embedding = model.encode([query])
    distances, indices = index.search(np.array(query_embedding, dtype="float32"), k=3)

    retrieved_logs = [logs[i] for i in indices[0]]
    context = "\n".join(retrieved_logs)


    print("\nRelevant Logs:\n")
    for log in retrieved_logs:
        print(log)

    # Ollama via OpenAI-compatible API
    client = OpenAI(
        base_url="http://localhost:11434/v1",
        api_key="ollama",  # required by client but unused by Ollama
    )

    prompt = f"""You are an incident investigation assistant.

Analyze the logs and identify:
- probable root cause
- affected systems
- timeline

Logs:
{context}
"""

    response = client.chat.completions.create(
        model="qwen3:4b-instruct", 
        messages=[{"role": "user", "content": prompt}]
    )
    
    print("\nAnalysis:\n")
    print(response.choices[0].message.content)   

if __name__ == "__main__":
    main()
