import google.generativeai as genai
import toml
import os

# --- Load API Key ---
try:
    # Load the secrets file
    secrets_path = os.path.join(".streamlit", "secrets.toml")
    secrets = toml.load(secrets_path)
    GEMINI_API_KEY = secrets["GEMINI_API_KEY"]

    # Configure the genai library
    genai.configure(api_key=GEMINI_API_KEY)
except Exception as e:
    print(f"--- ERROR ---")
    print(f"Could not load your API key from .streamlit/secrets.toml")
    print(f"Error details: {e}")
    print("Please make sure that file exists and the key is correct.")
    exit()

# --- Fetch Models ---
print("Fetching all models available to your API key...")
print("="*30)

model_found = False
for m in genai.list_models():
    # Check if the model supports the 'generateContent' method
    if 'generateContent' in m.supported_generation_methods:
        print(m.name)
        model_found = True

if not model_found:
    print("\n--- ERROR ---")
    print("No models supporting 'generateContent' were found for your API key.")
    print("This is the likely cause of the 404 error.")