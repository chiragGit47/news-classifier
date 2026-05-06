import google.generativeai as genai

genai.configure(api_key="AIzaSyBbw--Ddle6w6PNCsxU3E2n4scouQUL9uk")

model = genai.GenerativeModel('gemini-2.5-flash')

text = "suravansham  is not  a must watch movie"

prompt = f"""choose from recomanded or skip for the following movies. text is: {text} Answer with just one word either recomanded or skip."""

response = model.generate_content(prompt)

print(f"Text: {text}")
print(f"Sentiment: {response.text.strip()}")