#BPE tokenization using pre-trained  GPT-2tokenizer
from transformers import AutoTokenizer
from collections import Counter
tokenizer = AutoTokenizer.from_pretrained("gpt2")
text=input("Enter a sentence: ") or "I love learning python"

tokens=tokenizer.tokenize(text)

token_ids=tokenizer.convert_tokens_to_ids(tokens)
print("Original Sentence:",text)
print("BPE Tokens:",tokens)
print("Token IDs:",token_ids)
print("Length of tokens:",len(tokens))





 