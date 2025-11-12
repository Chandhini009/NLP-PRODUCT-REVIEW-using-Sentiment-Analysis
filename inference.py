from transformers import pipeline
from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.text_rank import TextRankSummarizer

# Load HuggingFace models
abstractive_model = pipeline("summarization", model="facebook/bart-large-cnn")
sentiment_analyzer = pipeline("sentiment-analysis")

def extractive_summary(text, sentence_count=3):
    """Extractive summary using TextRank from Sumy"""
    parser = PlaintextParser.from_string(text, Tokenizer("english"))
    summarizer = TextRankSummarizer()
    summary_sentences = summarizer(parser.document, sentence_count)
    summary = " ".join(str(sentence) for sentence in summary_sentences)
    if not summary:
        summary = text[:200] + "..."
    return summary

def summarize_reviews(text, summary_type="extractive"):
    text = text.strip()
    
    if summary_type == "extractive":
        summary = extractive_summary(text)
    else:
        summary = abstractive_model(
            text,
            max_length=130,
            min_length=30,
            do_sample=False
        )[0]["summary_text"]

    sentiment = sentiment_analyzer(text)
    return summary, sentiment
