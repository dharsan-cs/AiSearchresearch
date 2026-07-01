import numpy as np
import voyageai
import time
import json
import os

class Embedding:

    def __init__(self, save_dir="embeddings"):
        self.vo = voyageai.Client()
        self.model = "voyage-4"
        self.save_dir = save_dir
        self.max_batch_size = 30
        self.rpm = 3

        os.makedirs(self.save_dir, exist_ok=True)

    def get_embeddings(self, texts, filename):
        file_path = os.path.join(self.save_dir, f"{filename}.json")

        if os.path.exists(file_path):
            print("Loading cached embeddings...")
            return self._load(file_path)

        print("Generating new embeddings...")
        vectors = self._batch_embed(texts)

        self._save(file_path, vectors)

        return vectors  
    
    def _batch_embed(self, texts):
        vectors = []

        for i in range(0, len(texts), self.max_batch_size):
            batch = texts[i:i+self.max_batch_size]

            response = self.vo.embed(
                batch,
                model=self.model,
                input_type="document"
            )

            vectors.extend(response.embeddings)

            time.sleep(60 / self.rpm)

        return np.array( vectors ,dtype = np.float32 )

    def _save(self, file_path, vectors):
        data = {i: v.tolist() for i, v in enumerate(vectors)}

        with open(file_path, "w") as f:
            json.dump(data, f)

    def _load(self, file_path):
        with open(file_path, "r") as f:
            data = json.load(f)

        vectors = [v for _, v in sorted(data.items(), key=lambda x: int(x[0]))]
        print(f"Loaded {len(vectors)} embeddings from cache.")
        return np.array( vectors ,dtype = np.float32 ) 