import google.generativeai as genai

genai.configure(api_key="AQ.Ab8RN6LI5a--WrqTra602KOm6LVqbQlHg5SKOzdLhTIbtTwjwg")

for model in genai.list_models():
    if "generateContent" in model.supported_generation_methods:
        print(model.name)