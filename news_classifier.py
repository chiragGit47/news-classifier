import google.generativeai as genai
import csv
from articles import articles

genai.configure(api_key="AIzaSyBbw--Ddle6w6PNCsxU3E2n4scouQUL9uk")

model = genai.GenerativeModel('gemini-2.5-flash')

# Categories to classify into
CATEGORIES = ["Tech", "Sports", "Politics", "Entertainment"]

def classify_article(title, content):
    """Classify an article using Gemini API"""

    prompt = f"""Classify this news article into ONE of these categories: {', '.join(CATEGORIES)}

        Title: "{title}"
        Content: "{content}"

        Answer with ONLY the category name, nothing else."""
    

    response = model.generate_content(prompt)
    category = response.text.strip()
    return category

# Classify all articles
results = []

for article in articles:
    print(f"Classifying: {article['title']}...")
    category = classify_article(article['title'], article['content'])

    results.append({
        'id': article['id'],
        'title': article['title'],
        'predicted_category': category
    })

    print(f"  → {category}\n")

    with open('classified_articles.csv', 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['id', 'title', 'predicted_category'])
        writer.writeheader()
        writer.writerows(results)
        print("✓ Results saved to classified_articles.csv")
