from TestCase import query, page_a, page_b, source_a, source_b
from pydantic import BaseModel
from pydantic_ai import Agent
from pydantic_ai.settings import ModelSettings
from TestPrompt import prompt
import dotenv
import time

dotenv.load_dotenv() 

class DimensionEvaluation(BaseModel):
    difference: str
    leading_page: str
    reason: str

class OverallEvaluation(BaseModel):
    usefulness: DimensionEvaluation
    reliability: DimensionEvaluation
    articulation: DimensionEvaluation


agent = Agent( 
    model = 'gemini-2.5-flash' , 
    output_type=OverallEvaluation ,
    model_settings = ModelSettings( temperature=0.0 ) 
)

print("Running evaluation...")

t1 = time.time()

result = agent.run_sync( 
    prompt.format( 
        query = query , 
        source_a = source_a ,
        page_a = page_a , 
        source_b = source_b ,
        page_b = page_b 
    )
)

t2 = time.time()   

print(f"Evaluation completed in {t2 - t1:.2f} seconds.")
print(result.output.model_dump_json(indent=2))