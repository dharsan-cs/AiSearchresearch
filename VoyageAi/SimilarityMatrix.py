from TestCase2 import queries ,docs
import numpy as np
import voyageai
import dotenv

dotenv.load_dotenv() # Load environment variables from .env file

vo = voyageai.Client()

#Embed the query
query_embeddings= np.array( vo.embed( queries, model="voyage-4", input_type="query").embeddings )
print("Query embedding shape:", query_embeddings.shape)

#Embed the documents
doc_embeddings = np.array( vo.embed(  docs , model="voyage-4", input_type="document").embeddings )
print("Document embeddings shape:", doc_embeddings.shape)

# Normalize embeddings
query_embeddings = query_embeddings / np.linalg.norm( query_embeddings, axis=1, keepdims=True )
doc_embeddings = doc_embeddings / np.linalg.norm( doc_embeddings, axis=1, keepdims=True)

# Similarity matrix
# Rows = queries, Columns = documents
similarity_matrix = query_embeddings @ doc_embeddings.T

print("\nSimilarity Matrix")
print(similarity_matrix)
print("Shape:", similarity_matrix.shape)