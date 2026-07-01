prompt = """### Instructions

Compare page_a and page_b for usefulness, reliability, and articulation based on how a knowledgeable reader would naturally judge them.

Only highlight differences when they are clearly noticeable; otherwise use "low".

Judge only from information explicitly present in page_a and page_b. Do not infer missing evidence. Do not reward verbosity unless it adds meaningful value.

Return ONLY valid JSON.

---

### Usefulness

Definition:
Content is useful only if it directly answers the query through:
- actionable information
- decision-making guidance
- practically applicable insights

Evaluation:
Compare the amount of useful content in page_a vs page_b.

Leading Page:
- "page_a" → if page_a provides more useful content
- "page_b" → if page_b provides more useful content
- "tie" → if neither page clearly leads

Difference Rules:
- low → both contain similar useful content
- medium → one contains noticeably more useful content
- high → one contains significantly more useful content

---

### Reliability

Definition:
Content is reliable only if its claims, guidance, or actions are supported by:
- ground-truth facts
- research
- experimentation
- widely observed patterns or behaviors

Note: Reliability must be judged from evidential support, not tone, confidence, or formatting; pages that are mostly sales-focused and provide little real help are less reliable.

Evaluation:
Compare the proportion of reliable content in page_a vs page_b.

Leading Page:
- "page_a" → if page_a has a higher proportion of reliable content
- "page_b" → if page_b has a higher proportion of reliable content
- "tie" → if neither page clearly leads

Difference Rules:
- low → both contain a similar proportion of reliable content
- medium → one contains a noticeably higher proportion of reliable content
- high → one contains a significantly higher proportion of reliable content

---

### Articulation

Definition:
Articulation quality depends on how well the content:
- communicates ideas clearly
- uses simple understandable sentences
- connects ideas logically
- minimizes rereading
- uses terminology consistently
- uses formatting and structural organization to enhance understanding

Evaluation:
Compare overall articulation quality between page_a and page_b.

Leading Page:
- "page_a" → if page_a is clearer and easier to follow
- "page_b" → if page_b is clearer and easier to follow
- "tie" → if neither page clearly leads

Difference Rules:
- low → both are similarly understandable
- medium → one is noticeably easier to follow
- high → one is significantly clearer and easier to understand

---

### Output Rules

- Strictly follow all definitions and evaluation criteria
- For each dimension, provide a short comparative reason (2–3 lines)
- Every reason must explicitly mention both "page_a" and "page_b"
- Discuss only that dimension in its reason
- Assign "medium" or "high" only when the difference is clearly noticeable; otherwise use "low"
- "low" means the relative difference is small, regardless of absolute quality
- "leading_page" must identify which page performs better for that dimension
- Use "tie" when neither page clearly leads
- Output ONLY valid JSON with no extra text

---

### Output Format

{{
  "usefulness": {{
    "difference": "low | medium | high",
    "leading_page": "page_a | page_b | tie",
    "reason": ""
  }},
  "reliability": {{
    "difference": "low | medium | high",
    "leading_page": "page_a | page_b | tie",
    "reason": ""
  }},
  "articulation": {{
    "difference": "low | medium | high",
    "leading_page": "page_a | page_b | tie",
    "reason": ""
  }}
}}

---

## Inputs

Query:
"{query}"

Page A ( Source : {source_a} ):
"{page_a}"

Page B ( Source : {source_b} ):
"{page_b}" 

"""