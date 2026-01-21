import pandas as pd
import sqlite3
import numpy as np
from transformers import AutoTokenizer, AutoModelForSequenceClassification, Trainer, TrainingArguments
from datasets import Dataset
from sklearn.model_selection import train_test_split
import torch

DATABASE = "./data/data.db"
TOKENIZER = AutoTokenizer.from_pretrained("distilbert/distilbert-base-uncased")
MODEL = AutoModelForSequenceClassification.from_pretrained("distilbert/distilbert-base-uncased", num_labels=2)
MODEL_SAVE_PATH = "./models/trained_BERT_model"

def bert_model_training():
    conn = sqlite3.connect(DATABASE)
    df = pd.read_sql("SELECT * FROM BERT", conn)
    df = df.rename(columns={"PROBLEM": "text","SOLVABLE": "labels"})
    dataset = Dataset.from_pandas(df)   

    def tokenize_function(batch):
        return TOKENIZER(
            batch["text"],
            truncation=True,
            padding="max_length",
            max_length=128
        )

    tokenized_dataset = dataset.map(tokenize_function, batched=True)
    tokenized_dataset.set_format(type="torch",columns=["input_ids", "attention_mask", "labels"])

    training_args = TrainingArguments(
        output_dir="./results",
        per_device_train_batch_size=16,
        num_train_epochs=3,
        learning_rate=2e-5,
        weight_decay=0.01,
        logging_steps=50,
        save_strategy="epoch",
        report_to="none"
    )

    trainer = Trainer(
        model=MODEL,
        args=training_args,
        train_dataset=tokenized_dataset,
        tokenizer=TOKENIZER
    )
    trainer.train()
    MODEL.save_pretrained(MODEL_SAVE_PATH)
    TOKENIZER.save_pretrained(MODEL_SAVE_PATH)
    conn.close()

def bert_model_prediction(problems_list):
    tokenizer = AutoTokenizer.from_pretrained(MODEL_SAVE_PATH)
    model = AutoModelForSequenceClassification.from_pretrained(MODEL_SAVE_PATH)
    model.eval()

    inputs = tokenizer(
        problems_list,
        truncation=True,
        padding=True,
        max_length=128,
        return_tensors="pt"
    )

    with torch.no_grad():
        outputs = model(**inputs)

    predictions = np.argmax(outputs.logits.cpu().numpy(), axis=1)
    return predictions.tolist()
