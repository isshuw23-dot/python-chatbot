import google.generativeai as genai

genai.configure(
    api_key="AQ.Ab8RN6IsAmQWttiZUZAbzBM3DjyRIrSmH3aA6WefYMCrUjyF4Q"
)

model = genai.GenerativeModel(
    "gemini-2.0-flash"
)

response = model.generate_content(
    "Hello"
)

print(response.text)