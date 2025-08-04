from datasets import load_dataset
from transformers import BertForTokenClassification, Trainer, TrainingArguments

dataset = load_dataset("json", data_files="bio_ner_dataset.json", split="train")
print(dataset[0])

label_list = ["O", "B-SKILL", "I-SKILL"]
label_to_id = {label: i for i, label in enumerate(label_list)}
id_to_label = {i: label for label, i in label_to_id.items()}


from transformers import BertTokenizerFast

tokenizer = BertTokenizerFast.from_pretrained("bert-base-cased")

def tokenize_and_align_labels(example):
  tokenized_inputs = tokenizer(example["tokens"],
                                truncation=True,
                                is_split_into_words=True)

  labels = []
  word_ids = tokenized_inputs.word_ids()
  previous_word_idx = None
  for word_idx in word_ids:
    if word_idx is None:
      labels.append(-100)
    elif word_idx != previous_word_idx:
      labels.append(label_to_id[example["tags"][word_idx]])
    else:
      labels.append(label_to_id[example["tags"][word_idx]])
    previous_word_idx = word_idx

  tokenized_inputs["labels"] = labels
  return tokenized_inputs

tokenized_dataset = dataset.map(tokenize_and_align_labels)

model = BertForTokenClassification.from_pretrained(
    "bert-base-cased",
    num_labels=len(label_list)
)

training_args = TrainingArguments(
    output_dir="./ner_model",
    eval_strategy="steps",
    eval_steps=100,
    save_steps=200,
    per_device_train_batch_size=8,
    num_train_epochs=3,
    logging_dir="./logs",
    logging_steps=10
)

trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=tokenized_dataset,
    tokenizer=tokenizer
)

trainer.train()
