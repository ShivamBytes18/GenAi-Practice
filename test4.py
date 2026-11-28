from collections import Counter
text = "python rag python ai rag python"

words = text.split()

counter = Counter(words)
print(counter["python"])