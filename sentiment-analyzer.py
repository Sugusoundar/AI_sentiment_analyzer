!pip install -q transformers torch

from transformers import pipeline
sentiment_analyzer=pipeline("sentiment-analysis",model="")
print("AI sentiment analyzer is ready")

def analyzer(text):
  if not text.strip():
    print("Enter a valid text")
    return
  result=sentiment_analyzer(text)[0]
  label=result["label"]
  confidence=result["score"]*100
  print("Input:",text)
  print("Sentiment:",label)
  print(f"Confidence {confidence.2f}%")
  return result

while True:
  user_text=("\n Enter a input(or type exit):")
  if user_text.lower=="exit":
    print("Thankyou for using AI sentiment analyzer")
    break
  analyzer(user_text)
