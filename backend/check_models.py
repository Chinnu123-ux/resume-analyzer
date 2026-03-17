from google import genai

client = genai.Client(api_key="AIzaSyCEF4QrREGfManU5WpBrs8NSCeX1wmqplQ")

models = client.models.list()

for m in models:
    print(m.name)