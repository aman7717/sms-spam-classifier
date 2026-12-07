import pandas as pd

rows = [
    ("ham", "Bhai kal subah 8 baje college lab ke liye nikalna hai, time par aa jana."),
    ("ham", "Hey are we still meeting for lunch at 1 PM?"),
    ("ham", "Don't forget to bring the assignment notebook tomorrow."),
    ("ham", "Mom asked when you will reach home today."),
    ("ham", "Can you send me the notes from today's lecture?"),
    ("ham", "Let's catch up over chai in the evening."),
    ("ham", "Your OTP for login is 482910. Do not share it with anyone."),
    ("ham", "Meeting rescheduled to 4 PM in seminar hall."),
    ("ham", "Thanks for helping me fix that bug yesterday!"),
    ("ham", "Going to the market, need anything from there?"),
    ("spam", "URGENT! You have won a FREE iPhone 15. Click http://bit.ly/claim-now to claim your prize!"),
    ("spam", "Congratulations! You won Rs 50,000 lottery cash reward. Call 9876543210 now!"),
    ("spam", "FREE entry in 2 a wkly comp to win FA Cup final tkts! Text FA to 87121 to receive entry!"),
    ("spam", "Limited time offer! Get 90% discount on luxury watches. Visit http://spamm-deal.example.com today!"),
    ("spam", "WINNER!! As a valued network customer you have been selected to receive a 1000 pound prize reward!"),
    ("spam", "Alert: Your bank account will be blocked today. Verify KYC immediately at http://fake-bank-verify.example.com"),
    ("spam", "Earn Rs 10,000 daily from home without investment! Message YES on WhatsApp now."),
    ("spam", "You have a special bonus voucher waiting! Claim free recharge before midnight."),
    ("spam", "Congrats! Your mobile number won a gift hamper. Click link to redeem now."),
    ("spam", "Act fast! Loan approved at 0% interest in 5 minutes. Apply at http://instant-loan-offer.example.com"),
]

df = pd.DataFrame(rows, columns=["label", "message"])
df.to_csv("spam.csv", index=False)
print("spam.csv created successfully!")