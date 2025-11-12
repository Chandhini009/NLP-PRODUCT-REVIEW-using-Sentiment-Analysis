import pandas as pd
from transformers import T5Tokenizer, T5ForConditionalGeneration, Trainer, TrainingArguments

tokenizer = T5Tokenizer.from_pretrained("t5-small")
model = T5ForConditionalGeneration.from_pretrained("t5-small")

train_df = pd.read_csv("train.csv")
val_df = pd.read_csv("val.csv")

def preprocess_function(examples):
    inputs = ["summarize: " + text for text in examples["review"]]
    model_inputs = tokenizer(inputs, max_length=512, truncation=True)
    labels = tokenizer(examples["summary"], max_length=150, truncation=True)
    model_inputs["labels"] = labels["input_ids"]
    return model_inputs

train_args = TrainingArguments(
    output_dir="./results",
    evaluation_strategy="epoch",
    learning_rate=2e-5,
    per_device_train_batch_size=4,
    per_device_eval_batch_size=4,
    num_train_epochs=1,
    weight_decay=0.01,
    save_total_limit=1,
)

trainer = Trainer(
    model=model,
    args=train_args,
    train_dataset=train_df,
    eval_dataset=val_df,
    tokenizer=tokenizer,
)

trainer.train()
model.save_pretrained("trained_model")
tokenizer.save_pretrained("trained_model")
