import openai 
import pandas as pd

#add API key
openai.api_key = "sk-projxxx"
client = openai

#read email
with open("emails/sample_logs.txt","r")as file:
    emails = file.read()
print("===Emails Loaded")
print(emails) 

#prompt 
prompt = f"""You are a cybersecurity assistant.

Analyze each email and classify it as:
- Safe
- Suspicious
- Phishing

For each email, also give a confidence score (0 to 100) indicating how sure you are about your classification.

IMPORTANT:
- Respond in English only.
- Return in this format:

Email Subject - Risk - Short Reason - Confidence(%)

Emails:{emails}
"""
print("\n===Sending request to OpenAI===")

# Send to OpenAI and get answer
response = client.responses.create(
    model="gpt-5.4-mini",
    input=prompt
)

# Extract AI text
answer = response.output[0].content[0].text

# Print answer
print(answer)

# Suppose 'answer' is the AI response string
lines = answer.split("\n")
data = []

lines = answer.split("\n")
for line in lines:
    if " - " in line:
        parts = line.split(" - ")
        subject = parts[0].strip()
        risk = parts[1].strip()
        reason = parts[2].strip() if len(parts) > 2 else ""
        confidence = parts[3].strip().replace("%", "") if len(parts) > 3 else "100"

        try:
            confidence = float(confidence)
        except:
            confidence = 100.0

        data.append([subject, risk, reason, confidence])

# Create a DataFrame
df = pd.DataFrame(data, columns=["Email", "Risk", "Reason", "Confidence"])
print(df.head())  # Check your data

#save a result to csv
df.to_csv("email_classification.csv", index=False)
print("Saved to email_classification.csv")
print(df.head())

# count how many phishing emails
print("\nSummary:")
print(df["Risk"].value_counts())