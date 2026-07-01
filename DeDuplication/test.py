from DeDuplication import DeDuplication
from TestCase import Texts

print(f"{len(Texts)} Texts to be deduplicated")

dedup = DeDuplication(texts=Texts)

result = dedup.deduplicate()

print("Deduplication Over")