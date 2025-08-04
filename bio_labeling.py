from transformers import BertTokenizerFast
import re
import pandas as pd
import ast
import json

tokenizer = BertTokenizerFast.from_pretrained("bert-base-cased")

def tag_bio(text, skill_list):
  encoding = tokenizer(text, return_offsets_mapping=True, truncation=True)
  tokens = tokenizer.convert_ids_to_tokens(encoding["input_ids"])
  offsets = encoding["offset_mapping"]
  bio_tags = ['O'] * len(tokens)
  lower_text = text.lower()
  skill_spans = []
  for skill in skill_list:
    for match in re.finditer(re.escape(skill.lower()), lower_text):
      skill_spans.append((match.start(), match.end()))
  for i, (start, end) in enumerate(offsets):
    if start == 0 and end == 0:
      continue  # special tokens
    for skill_start, skill_end in skill_spans:
      if start >= skill_start and end <= skill_end:
        bio_tags[i] = 'B-SKILL' if start == skill_start else 'I-SKILL'
        break
  return tokens, bio_tags


df = pd.read_csv("processed_postings.csv").head(2000)

examples = []
for _, row in df.iterrows():
  text = str(row["job_summary"])
  try:
    skills = ast.literal_eval(row["extracted_technologies"])
    if not isinstance(skills, list):
      continue
  except:
    continue
  tokens, tags = tag_bio(text, skills)
  examples.append({"tokens": tokens, "tags": tags})

# Save as JSON
with open("bio_ner_dataset.json", "w") as f:
    json.dump(examples, f, indent=2)