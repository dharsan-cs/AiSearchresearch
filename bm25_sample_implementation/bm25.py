from rank_bm25 import BM25Okapi
from tokenizer import SimpleTokenizer

# Your chunks
chunks = [
    "A panda is a black and white animal",
    "The dog is white",
    "The cat is black",
    "The panda is neither a cat nor a dog",
    "The red panda is red",
    "The cat is animal living in street",
    "Black is black, there's really no more hope I’m in the dark, I find it hard to believe Black is black, it's never too late Black is black, I still have hope Black is black, I still have hope Black is black, I still have hope Black is black, there's really no more hope I’m in the dark, I find it hard to believe Black is black, it's never too late Black is black, I still have hope Black is black, I still have hope Black is black, I still have hope"
]

# Tokenize (VERY IMPORTANT)
tokenizer = SimpleTokenizer(stopwords="en")
tokenized_chunks = tokenizer.batch_tokenize(chunks)

# Create BM25 model
bm25 = BM25Okapi(tokenized_chunks)

# Query
query = "cat black"
tokenized_query = tokenizer.tokenize(query)

# Get scores
scores = bm25.get_scores(tokenized_query)

# Normalize scores to 0-1 range
min_score = min(scores)
max_score = max(scores)
normalized_scores = [(score - min_score) / (max_score - min_score) for score in scores]

# Print results
for i, score in enumerate(normalized_scores):
    print(f"Chunk {i}: Score = {normalized_scores[i]}")