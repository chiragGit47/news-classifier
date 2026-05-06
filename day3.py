from transformers import pipeline

ner = pipeline("ner")

text = "Apple Inc. is headquartered in Cupertino, California. Tim Cook is the CEO."

results = ner(text)

print("Text:", text)
print("\nEntities found:")
for entity in results:
    print(f"  {entity['word']}: {entity['entity']} (confidence: {entity['score']:.3f})")