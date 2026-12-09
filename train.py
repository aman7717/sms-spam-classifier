import csv
import re
from collections import Counter


def tokenize(text):
  text = text.lower()
  text = re.sub(r"http\S+|www\.\S+", " url_token ", text)
  tokens = re.findall(r"[a-z0-9']+", text)
  return [t for t in tokens if len(t) > 1]


def load_and_preprocess(csv_path="spam.csv"):
  spam_counts = Counter()
  ham_counts = Counter()
  vocab = set()
  spam_msgs = 0
  ham_msgs = 0

  with open(csv_path, mode="r", encoding="latin-1", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
      label = (row.get("v1") or row.get("label") or "").strip().lower()
      msg = (row.get("v2") or row.get("message") or "").strip()
      if label not in ("spam", "ham") or not msg:
        continue

      tokens = tokenize(msg)
      vocab.update(tokens)

      if label == "spam":
        spam_msgs += 1
        spam_counts.update(tokens)
      else:
        ham_msgs += 1
        ham_counts.update(tokens)

  return spam_msgs, ham_msgs, len(vocab)


if __name__ == "__main__":
  spam_count, ham_count, vocab_size = load_and_preprocess("spam.csv")
  print(f"Loaded {spam_count} spam and {ham_count} ham messages.")
  print(f"Vocabulary size: {vocab_size}")