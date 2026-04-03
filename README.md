# AI Phishing Email Detection Project

## Description
This project uses AI (OpenAI GPT) to automatically classify emails as **Safe**, **Suspicious**, or **Phishing**.  
It also provides a **confidence score** for each email and saves the results in a CSV file.

## Features
- Automated email classification using AI
- Provides reason for each classification
- Outputs confidence score (0-100%)
- Saves results to `email_classification.csv`
- Counts how many phishing emails are in your dataset

## Technologies Used
- Python
- OpenAI API
- Pandas

## How to Run
1. Put your email samples in `emails/sample_logs.txt`.
2. Add your OpenAI API key in `ai_extract.py`.
3. Install dependencies:

```bash
pip install openai pandas
