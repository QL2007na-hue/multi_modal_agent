from transformers import pipeline

# 使用情感分析模型判断问题类型
intent_classifier = pipeline("text-classification", model="distilbert-base-uncased-finetuned-sst-2-english")

def detect_intent(text):
    result = intent_classifier(text)[0]
    if result['label'] == 'NEGATIVE':
        return 'complaint'
    return 'faq'