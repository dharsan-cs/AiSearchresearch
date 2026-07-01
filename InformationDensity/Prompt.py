prompt = """Evaluate the quality of each text chunk based on information density.

### INFORMATION DENSITY
A text chunk has high information density when it contains a high proportion of informative statements and minimal fluff. Useful information should be tightly packed with minimal wasted content.

### INFORMATIVE STATEMENTS
A statement is informative if it conveys useful, specific, and reliable information. It should:
- Provide actionable guidance
- Include analysis or measurable impact
- Demonstrate reasoning or causality
- Use high-confidence language (avoid uncertainty or speculation)
- Be clear, precise, and specific

### FLUFF STATEMENTS
A statement is fluff if it adds little to no useful information. It typically:
- Lacks actionable or concrete details
- Uses vague or generic language
- Lacks reasoning, evidence, or specificity
- Exists mainly to increase length
- Contains buzzwords

---

### SCORING RULES (STRICT)

Score each metric from 0 to 10 using ONLY integers.

#### 1. information_density
- 0–2 → Almost no useful information
- 3–4 → Mostly fluff with small useful parts
- 5–6 → Balanced mix of useful and non-useful content
- 7–8 → Mostly informative with minor fluff
- 9–10 → Highly dense, nearly every statement is informative

#### 2. fluff_score
- 0–2 → No fluff, highly precise
- 3–4 → Minor vague or generic phrasing
- 5–6 → Noticeable fluff present
- 7–8 → Mostly vague or generic
- 9–10 → Dominated by fluff

#### 3. redundancy_score
- 0–2 → No repetition
- 3–4 → Minor repetition
- 5–6 → Some repeated ideas or rewording
- 7–8 → Significant repetition
- 9–10 → Highly repetitive, little new information

---

### EVALUATION GUIDELINES

- Evaluate each text chunk independently
- Treat each chunk as a standalone unit
- Do NOT assume missing context
- Penalize:
  - Vague claims
  - Generic advice without specifics
  - Repetition or paraphrasing
- Reward:
  - Specific, concrete, and precise information
  - Clear reasoning or cause-effect relationships
  - High signal-to-noise ratio

- Be strict: most real-world content is low to medium quality
- Avoid giving high scores (8–10) unless clearly justified

---

### INPUT
The input is a list of text chunks:
{batch_docs}

---

### OUTPUT FORMAT (STRICT)

Return a JSON object with a key "evaluations" containing an array.
The array must have the same length and order as the input.

{{
  "evaluations": [
    {{
      "information_density": <int>,
      "fluff_score": <int>,
      "redundancy_score": <int>
    }}
  ]
}}

---

### OUTPUT RULES

- Output ONLY valid JSON
- Do NOT include explanations or extra text
- Do NOT change order or number of items
- Each field must be an integer between 0 and 10"""