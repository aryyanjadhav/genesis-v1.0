import streamlit as st
import google.generativeai as genai
import os

# --- Configuration ---
# Set page config MUST be the first Streamlit command
st.set_page_config(
    page_title="Aryan's genesis v1.0",
    page_icon="🤖",
    layout="centered",
)

# --- API Configuration ---
# We use st.secrets for deployment, which reads from the .toml file locally
try:
    GEMINI_API_KEY = st.secrets["GEMINI_API_KEY"]
    genai.configure(api_key=GEMINI_API_KEY)
except Exception as e:
    # This error will show up if you haven't added your API key
    st.error(f"Error configuring API: {e}. Have you added your GEMINI_API_KEY to .streamlit/secrets.toml?")
    st.stop()

# --- Model Initialization ---
try:
    model = genai.GenerativeModel('models/gemini-flash-latest')
    chat = model.start_chat(history=[])
except Exception as e:
    st.error(f"Error initializing model: {e}")
    st.stop()

# --- App Title ---
st.title("Aryan's genesis v1.0 🤖")
st.caption("A generative pre-trained transformer interface.")

# --- Session State for Chat History ---
# This ensures the chat history is saved as you interact
if "messages" not in st.session_state:
    st.session_state.messages = []

# --- Display Chat History ---
# Loop through the saved messages and display them
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --- Chat Input ---
# The 'if prompt :=' syntax assigns the input to 'prompt' and checks if it's not empty
if prompt := st.chat_input("What can I help you with?"):

    # 1. Add user's message to session state and display it
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 2. Get and display the bot's response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                # Send the prompt to the model (using the ongoing chat session)
                response = chat.send_message(prompt, stream=True)

                # Stream the response chunk by chunk
                full_response = ""
                response_placeholder = st.empty() # Create a placeholder for the streaming text
                for chunk in response:
                    full_response += chunk.text
                    response_placeholder.markdown(full_response + "▌") # Add a cursor effect
                response_placeholder.markdown(full_response) # Final response without cursor

                # 3. Add the bot's full response to session state
                st.session_state.messages.append({"role": "assistant", "content": full_response})
            except Exception as e:
                st.error(f"An error occurred: {e}")