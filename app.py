import pickle
import streamlit as st
from train import predict_message

st.set_page_config(
    page_title="Spam Message Detector", page_icon="📩", layout="centered"
)


@st.cache_resource
def load_model():
  with open("spam_model.pkl", "rb") as f:
    return pickle.load(f)


st.title("📩 Spam vs. Not Spam Detector")
st.write(
    "Koi bhi SMS ya message neeche daalo aur check karo ki woh **Spam** hai"
    " ya **Not Spam**."
)

try:
  model = load_model()
except FileNotFoundError:
  st.error("`spam_model.pkl` nahi mila. Pehle `python train.py` run karo.")
  st.stop()

col1, col2 = st.columns(2)
if "msg_input" not in st.session_state:
  st.session_state.msg_input = ""

with col1:
  if st.button("Sample Spam Message"):
    st.session_state.msg_input = (
        "URGENT! You won a FREE iPhone 15. Click http://bit.ly/claim-now to"
        " claim prize!"
    )

with col2:
  if st.button("Sample Normal Message"):
    st.session_state.msg_input = (
        "Bhai kal subah 8 baje college lab ke liye nikalna hai, time par aa"
        " jana."
    )

message = st.text_area(
    "Apna message yahan likho:",
    key="msg_input",
    height=130,
    placeholder="Jaise: Congratulations! You have won cashback...",
)

if st.button("Check Message", type="primary"):
  clean_msg = message.strip()
  if not clean_msg:
    st.warning("Pehle koi message toh likho!")
  else:
    pred, spam_p, ham_p = predict_message(model, clean_msg)
    spam_prob = spam_p * 100
    ham_prob = ham_p * 100

    if pred == 1:
      st.error(f"🚨 **SPAM** ({spam_prob:.1f}% confidence)")
    else:
      st.success(f"✅ **NOT SPAM** ({ham_prob:.1f}% confidence)")

    st.caption(
        f"Spam probability: {spam_prob:.1f}% | Not Spam probability:"
        f" {ham_prob:.1f}%"
    )