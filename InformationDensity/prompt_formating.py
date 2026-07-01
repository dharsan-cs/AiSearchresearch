from EdgeTestCase import docs
from Prompt import prompt

text = prompt.format(batch_docs=docs)

with open('test_prompt.txt', 'w', encoding='utf-8') as f:
    f.write(text)