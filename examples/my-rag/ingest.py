from pathlib import Path
import chromadb
from sentence_transformers import SentenceTransformer

MODEL = "intfloat/multilingual-e5-small"

def read_chunks(folder="files"):
    chunks = []
    for path in sorted(Path(folder).glob("*.md")):
        raw = path.read_text(encoding="utf-8")
        title, *parts = raw.split("\n## ")
        title = title.strip("# \n")
        for part in parts:
            head, _, body = part.partition("\n")
            text = f"{title} - {head.strip()}: {body.strip()}"
            chunks.append({"text": text, "source": path.name})
    return chunks

def main():
    chunks = read_chunks()
    model = SentenceTransformer(MODEL)
    vectors = model.encode(
        ["passage: " + c["text"] for c in chunks],
        normalize_embeddings=True,
    )

    db = chromadb.PersistentClient(path="db")
    if "shop" in [c.name for c in db.list_collections()]:
        db.delete_collection("shop")
    shop = db.create_collection(
        "shop", configuration={"hnsw": {"space": "cosine"}}
    )
    shop.add(
        ids=[str(i) for i in range(len(chunks))],
        documents=[c["text"] for c in chunks],
        metadatas=[{"source": c["source"]} for c in chunks],
        embeddings=vectors.tolist(),
    )
    print("اتخزّن:", shop.count(), "حتة")

if __name__ == "__main__":
    main()
