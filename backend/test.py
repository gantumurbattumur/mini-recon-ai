import google.generativeai as genai
genai.configure(api_key="AIzaSyBakUFsnvXZxp9kDfbqSh94OV5ATxFq9SE")
model = genai.GenerativeModel("gemini-2.5-flash")
print(model.generate_content("hello").text)
