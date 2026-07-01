from TestCase1 import query ,docs
import voyageai
import dotenv

dotenv.load_dotenv() # Load environment variables from .env file

vo = voyageai.Client()

reranking = vo.rerank(query, docs, model="rerank-2.5-lite")
for r in reranking.results:
    print(f"Document: {r.document}")
    print(f"Relevance Score: {r.relevance_score}")
    print()