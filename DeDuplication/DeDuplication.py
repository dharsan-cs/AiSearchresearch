from DisjointSetUnion import DisjointSetUnion
from Embeddings import Embedding
from collections import defaultdict
import faiss
import json
import hashlib
import os 


class DeDuplication:

    def __init__(self, texts):

        self.texts = texts
        self.threshold = float(os.getenv("SIMILARITY_THRESHOLD", 0.8))
        self.topK = int(os.getenv("TOP_K", 10))

        # hashkey
        self.hashkey = self._generate_hashkey(texts)

        # storage
        self.save_dir = "results"
        os.makedirs(self.save_dir, exist_ok=True)
        self.filepath = os.path.join(self.save_dir, f"{self.hashkey}.json")

        # components
        self.embedder = Embedding()
        self.uf = DisjointSetUnion(len(texts))

        # FAISS (dim = 1024 ,M = 32 for HNSW)
        self.index = faiss.IndexHNSWFlat(1024, 32 ,faiss.METRIC_INNER_PRODUCT)
        self.index.hnsw.efConstruction = 200
        self.index.hnsw.efSearch = 50

    def deduplicate(self):
        vectors = self.embedder.get_embeddings(self.texts, self.hashkey)
        
        faiss.normalize_L2(vectors)
        
        print(f"Adding {len(vectors)} | type: {vectors.dtype} | shape: {vectors.shape} to FAISS index.")

        self.index.add( vectors )
    
        print(f"Index built : {self.index.ntotal}. Starting deduplication...")

        for i, vec in enumerate(vectors):
            vec = vec.reshape(1, -1)

            D, I = self.index.search(vec, self.topK)

            for dist, idx in zip(D[0], I[0]):
                if idx != i and dist >= self.threshold:
                    self.uf.union(i, idx)

        groups = self.uf.groups()
        result = self._format(groups)
        self._save(result)

        return result

    def _format(self, groups):
        out = defaultdict(list)
        for root, indices in groups.items():
            for i in indices:
                out[root].append(self.texts[i])
        return dict(out)

    def _save(self, data):
        with open(self.filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

    def _generate_hashkey(self, texts):
        serialized = json.dumps(texts, ensure_ascii=False)
        return hashlib.sha256(serialized.encode()).hexdigest()