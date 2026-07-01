from TestCase3 import query ,text, table ,hybrid
import numpy as np
import voyageai
import dotenv

dotenv.load_dotenv() # Load environment variables from .env file

vo = voyageai.Client()

def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

#Embed the query
query_embedding = np.array( vo.embed( [ query ], model="voyage-4", input_type="query").embeddings[0] )
print("Query embedding shape:", query_embedding.shape)

#Embed the documents
doc_embeddings = np.array( vo.embed(  [text, table ,hybrid] , model="voyage-4", input_type="document").embeddings )
print("Document embeddings shape:", doc_embeddings.shape)

# ---- Compute similarities ----
similarities = np.array([ cosine_similarity(query_embedding, doc_emb)
    for doc_emb in doc_embeddings
])

# ---- Rank documents ----
ranked_indices = np.argsort(similarities)[::-1]

print("\n=== Ranked Results ===\n")
for rank, idx in enumerate(ranked_indices):
    print(f"Rank {rank+1} | Doc {idx} | Score: {similarities[idx].item():.4f}")