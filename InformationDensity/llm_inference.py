from HardTestCase import docs
from pydantic import BaseModel
from pydantic_ai import Agent
from typing import List
from Prompt import prompt
import dotenv
import time

dotenv.load_dotenv()  # Load environment variables from .env file

class TextChunkEvaluation(BaseModel):
    information_density: float
    fluff_score: float
    redundancy_score: float

class OverallEvaluation(BaseModel):
    evaluations: list[TextChunkEvaluation]

agent = Agent( 'gemini-2.5-flash', output_type=OverallEvaluation )

batch_size = 10

output:List[TextChunkEvaluation] = []

print(f"Total documents: {len(docs)} | Batch size: {batch_size} | Total batches: {(len(docs) + batch_size - 1) // batch_size}")

t1 = time.time()

for i in range(0, len(docs), batch_size):
    batch = docs[i:i+batch_size]
    result = agent.run_sync( prompt.format( batch_docs = batch ) )

    if len(result.output.evaluations) != len(batch):
        raise ValueError(f"Output count {len( result.output.evaluations )} does not match input count {len(batch)}")

    output.extend(result.output.evaluations)

t2 = time.time()
print(f"Total evaluation time: {t2 - t1:.2f} seconds")

for i,evaluation in enumerate(output):
    print(f"Text Chunk {i} | ID: {evaluation.information_density} | Fluff: {evaluation.fluff_score} | Rep: {evaluation.redundancy_score}")