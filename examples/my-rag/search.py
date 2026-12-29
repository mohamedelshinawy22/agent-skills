import sys
import chromadb
from sentence_transformers import SentenceTransformer
from ingest import MODEL

model = SentenceTransformer(MODEL)
shop = chromadb.PersistentClient(path="db").get_collection("shop")

def search(question, k=3):
    vector = model.encode("query: " + question, normalize_embeddings=True)
    r = shop.query(query_embeddings=[vector.tolist()], n_results=k)
    rows = zip(r["documents"][0], r["metadatas"][0], r["distances"][0])
    return [
        {"text": t, "source": m["source"], "distance": d}
        for t, m, d in rows
    ]

if __name__ == "__main__":
    for hit in search(sys.argv[1]):
        text = hit["text"][:60]
        print(round(hit["distance"], 3), hit["source"], "|", text)
