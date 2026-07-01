import math
from collections import Counter, defaultdict

class TFIDFScorer:
    def __init__(self, tokenizer , decay = 0.9 ):
        if not (0 < decay < 1):
            raise ValueError("decay must be between 0 and 1")

        self.tokenizer = tokenizer
        self.decay = decay

        self.idf = {}
        self.num_docs = 0

        # cached data
        self.tokenized_docs = []
        self.tf_cache = []

    def fit(self, documents):
        """
        Tokenize once, compute TF + IDF, and cache everything.
        """
        self.tokenized_docs = self.tokenizer.batch_tokenize(documents)
        self.num_docs = len(self.tokenized_docs)

        doc_freq = defaultdict(int)
        self.tf_cache = []

        for tokens in self.tokenized_docs:
            tf_counts = Counter(tokens)
            self.tf_cache.append(tf_counts)

            for token in tf_counts.keys():  # already unique
                doc_freq[token] += 1

        self.idf = {
            token: math.log(self.num_docs / df)
            for token, df in doc_freq.items()
        }

    def _decayed_tf(self, frequency):
        return (1 - (self.decay ** frequency)) / (1 - self.decay)

    def _score_from_tf(self, tf_counts):
        score = 0.0
        for token, freq in tf_counts.items():
            score += self._decayed_tf(freq) * self.idf.get(token, 0.0)
        return score

    def batch_score(self, normalize=False):
        """
        Score ALL documents from cached TF (no re-tokenization)
        """
        scores = []

        for tokens, tf_counts in zip(self.tokenized_docs, self.tf_cache):
            score = self._score_from_tf(tf_counts)

            if normalize and tokens:
                score /= len(tokens)

            scores.append(score)

        return scores