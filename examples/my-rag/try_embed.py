from sentence_transformers import SentenceTransformer

model = SentenceTransformer("intfloat/multilingual-e5-small")

a = model.encode("query: عايز أرجّع الخلاط", normalize_embeddings=True)
b = model.encode("passage: مدة الاسترجاع 14 يوم", normalize_embeddings=True)
c = model.encode("passage: التوصيل للمحافظات 5 أيام", normalize_embeddings=True)

print(a.shape)
print(a[:4])
print("الاسترجاع:", round(float(a @ b), 3))
print("التوصيل:  ", round(float(a @ c), 3))
