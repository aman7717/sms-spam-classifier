import csv
import math
import pickle
import re
from collections import Counter


def tokenize(text):
  text = text.lower()
  text = re.sub(r"http\S+|www\.\S+", " url_token ", text)
  tokens = re.findall(r"[a-z0-9']+", text)
  return [t for t in tokens if len(t) > 1]


def train_naive_bayes(csv_path="spam.csv", alpha=1.0):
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

  total_msgs = spam_msgs + ham_msgs
  spam_total_words = sum(spam_counts.values())
  ham_total_words = sum(ham_counts.values())
  vocab_size = max(len(vocab), 1)

  model = {
      "alpha": alpha,
      "vocab_size": vocab_size,
      "spam_msgs": spam_msgs,
      "ham_msgs": ham_msgs,
      "total_msgs": total_msgs,
      "spam_total_words": spam_total_words,
      "ham_total_words": ham_total_words,
      "spam_counts": dict(spam_counts),
      "ham_counts": dict(ham_counts),
  }
  return model


def predict_message(model, text):
  tokens = tokenize(text)
  alpha = model["alpha"]
  v_size = model["vocab_size"]

  log_p_spam = math.log(max(model["spam_msgs"], 1) / max(model["total_msgs"], 1))
  log_p_ham = math.log(max(model["ham_msgs"], 1) / max(model["total_msgs"], 1))

  spam_denom = model["spam_total_words"] + alpha * v_size
  ham_denom = model["ham_total_words"] + alpha * v_size

  for tok in tokens:
    c_spam = model["spam_counts"].get(tok, 0)
    c_ham = model["ham_counts"].get(tok, 0)
    log_p_spam += math.log((c_spam + alpha) / spam_denom)
    log_p_ham += math.log((c_ham + alpha) / ham_denom)

  max_log = max(log_p_spam, log_p_ham)
  exp_spam = math.exp(log_p_spam - max_log)
  exp_ham = math.exp(log_p_ham - max_log)
  spam_prob = exp_spam / (exp_spam + exp_ham)
  ham_prob = exp_ham / (exp_spam + exp_ham)

  pred = 1 if spam_prob >= 0.5 else 0
  return pred, spam_prob, ham_prob


if __name__ == "__main__":
  trained_model = train_naive_bayes("spam.csv", alpha=1.0)
  with open("spam_model.pkl", "wb") as f:
    pickle.dump(trained_model, f)

  print(
      "Model trained successfully! Total messages:"
      f" {trained_model['total_msgs']}"
  )
  print("Saved spam_model.pkl")