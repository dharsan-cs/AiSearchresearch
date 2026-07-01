from TestCase2 import queries, docs
import numpy as np
import voyageai
import dotenv

dotenv.load_dotenv()

vo = voyageai.Client()

# Embed queries
query_embeddings = np.array(
    vo.embed(
        queries,
        model="voyage-4",
        input_type="query"
    ).embeddings
)

# Embed documents
doc_embeddings = np.array(
    vo.embed(
        docs,
        model="voyage-4",
        input_type="document"
    ).embeddings
)

print("Query embedding shape:", query_embeddings.shape)
print("Document embedding shape:", doc_embeddings.shape)

# Normalize embeddings
query_norm = query_embeddings / np.linalg.norm(query_embeddings, axis=1, keepdims=True)
doc_norm = doc_embeddings / np.linalg.norm(doc_embeddings, axis=1, keepdims=True)

# Similarity matrix
# Rows = Documents
# Columns = Queries
similarity_matrix = doc_norm @ query_norm.T

print("\nSimilarity Matrix Shape:", similarity_matrix.shape)
print(similarity_matrix)