import streamlit as st

st.set_page_config(page_title="SMS Spam Classifier", page_icon="📩")

st.title("📩 SMS Spam Classifier")
st.write("Enter a message below to check whether it is **Spam** or **Normal (Ham)**.")

if "msg_input" not in st.session_state:
  st.session_state.msg_input = ""

col1, col2 = st.columns(2)

with col1:
  if st.button("Sample Spam Message"):
    st.session_state.msg_input = (
        "URGENT! You won a FREE iPhone 15. Click http://bit.ly/win-now to "
        "claim prize!"
    )

with col2:
  if st.button("Sample Normal Message"):
    st.session_state.msg_input = (
        "Bhai kal subah 8 baje college lab ke liye nikalna hai, late mat "
        "ho jana."
    )

user_msg = st.text_area(
    "Message Text:",
    key="msg_input",
    height=130,
    placeholder="Type or paste an SMS message here...",
)

if st.button("Predict"):
  if not user_msg.strip():
    st.warning("Please enter a message first.")
  else:
    st.info("UI ready! Model integration coming in the next update.")