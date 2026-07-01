import re
import string
from typing import List, Optional, Set, Union
from stopwords import STOPWORDS_EN, STOPWORDS_EN_PLUS


class SimpleTokenizer:
    def __init__(self, stopwords: Optional[Union[Set[str], str]] = None):
        """
        Args:
            stopwords:
                - "en" → use STOPWORDS_EN
                - "en_plus" → use STOPWORDS_EN_PLUS
                - set → custom stopwords
                - None → no stopword removal
        """
        self.stopwords = self._load_stopwords(stopwords)

        # Precompile regex for speed
        self.punctuation_regex = re.compile(f"[{re.escape(string.punctuation)}]")

    def _load_stopwords(self, stopwords) -> Set[str]:
        if stopwords is None:
            return set()

        if isinstance(stopwords, set):
            return stopwords

        if isinstance(stopwords, str):
            key = stopwords.lower()

            if key == "en":
                return STOPWORDS_EN
            elif key == "en_plus":
                return STOPWORDS_EN_PLUS
            else:
                raise ValueError(f"Unsupported stopword type: {stopwords}")

        raise TypeError("stopwords must be None, a set, or a string ('en', 'en_plus')")

    def normalize(self, text: str) -> str:
        """
        Lowercase + remove punctuation
        """
        text = text.lower()
        text = self.punctuation_regex.sub(" ", text)
        return text

    def tokenize(self, text: str) -> List[str]:
        """
        Full pipeline:
        normalize → split → remove stopwords
        """
        text = self.normalize(text)
        tokens = text.split()

        if self.stopwords:
            tokens = [t for t in tokens if t not in self.stopwords]

        return tokens

    def batch_tokenize(self, texts: List[str]) -> List[List[str]]:
        """
        Tokenize multiple documents
        """
        return [self.tokenize(text) for text in texts]