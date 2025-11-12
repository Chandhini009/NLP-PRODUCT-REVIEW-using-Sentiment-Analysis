# 📝 Review Summarizer: Pros & Cons Generator

## 🎯 Objective
This project builds an **NLP-based system** that automatically summarizes large volumes of product reviews into concise **pros and cons** using both **extractive** and **abstractive** summarization techniques, along with **sentiment analysis**.

---

## 🚀 Features
- Summarize reviews into key **pros and cons**
- Two summarization modes:
  - **Extractive:** Selects key sentences using TextRank (`sumy`)
  - **Abstractive:** Generates paraphrased summaries using `facebook/bart-large-cnn`
- **Sentiment scoring** using Hugging Face’s sentiment pipeline
- Simple and interactive **Streamlit web interface**
- Supports input or upload of product reviews (Amazon, Yelp, etc.)

---

## 🧠 Tech Stack
| Component | Library |
|------------|----------|
| Frontend / UI | Streamlit |
| Abstractive Summarization | Hugging Face Transformers (`facebook/bart-large-cnn`) |
| Extractive Summarization | Sumy (TextRank) |
| Sentiment Analysis | Transformers pipeline |
| Dataset | `train.csv`, `val.csv` (50 + 10 sample reviews) |

---

## ⚙️ Installation
1. **Clone or unzip** the project folder:
   ```bash
   git clone <repo_url>
   cd NLP_Review_Summarizer

## Activate the  Virtual Environment 

venv\Scripts\activate

## To Run Streamlit app

streamlit run app.py
