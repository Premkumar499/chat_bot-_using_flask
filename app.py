import streamlit as st
import os
# New import: OpenAI client for API calls
from openai import OpenAI
# Importing necessary message types from langchain_core
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage 


# --- NOTE ON API KEY ---
# The API key should be set as an environment variable for security.
# You can also use Streamlit Secrets in production.

# ---------------- PAGE SETUP ------------------
def init_page():
    """Sets up the Streamlit page configuration."""
    st.set_page_config(page_title="API Chatbot", page_icon="🌐")
    st.header("🌐 Hugging Face API Chatbot (Llama 3.1)")
    st.sidebar.title("Options")
    
    if st.sidebar.button("Clear Conversation"):
        st.session_state.messages = []
        init_messages()


# ---------------- CHAT MEMORY ------------------
def init_messages():
    """Initializes the chat history in Streamlit session state."""
    if "messages" not in st.session_state:
        # SystemMessage sets the persona, and AIMessage is the first visible greeting.
        st.session_state.messages = [
            SystemMessage(content="You are a helpful, friendly, and concise AI assistant named Llama."),
            AIMessage(content="Hello! How can I help you today? I am powered by a Llama 3.1 model via API.")
        ]


# ---------------- LOAD CLIENT ------------------
@st.cache_resource
def select_llm():
    """Initializes and returns the OpenAI client configured for the Hugging Face Router."""
    
    # 1. Initialize the OpenAI client
    try:
        # Try to get API key from environment variables or Streamlit secrets
        api_key = os.getenv("HUGGINGFACE_API_KEY")
        if not api_key:
            try:
                api_key = st.secrets["HUGGINGFACE_API_KEY"]
            except (KeyError, FileNotFoundError):
                st.error("HUGGINGFACE_API_KEY not found. Please set it as an environment variable or in Streamlit secrets.")
                st.stop()
        
        if not api_key or not api_key.startswith("hf_"):
            st.error("Invalid API key format. Please ensure you have a valid Hugging Face API key that starts with 'hf_'.")
            st.stop()

        client = OpenAI(
            base_url="https://router.huggingface.co/v1",
            api_key=api_key,
        )
        
        # Test the connection with a simple request
        try:
            test_response = client.chat.completions.create(
                model="meta-llama/Llama-3.1-8B-Instruct",
                messages=[{"role": "user", "content": "Hello"}],
                max_tokens=1
            )
            st.success("✅ API connection established successfully!")
        except Exception as test_error:
            if "401" in str(test_error):
                st.error("❌ API key authentication failed. Please check your Hugging Face API key.")
            elif "404" in str(test_error):
                st.error("❌ Model not found. Please verify the model is available on Hugging Face Router.")
            else:
                st.warning(f"⚠️ API test warning: {str(test_error)}")
        
        return client
    except Exception as e:
        st.error(f"Error initializing OpenAI client: {e}")
        st.stop()


# ---------------- GENERATE ANSWER ------------------

def get_answer(client, chat_messages):
    """Generate response using direct OpenAI client instead of separate API."""
    messages = []
    
    for msg in chat_messages:
        # Properly detect message types
        if isinstance(msg, SystemMessage):
            role = "system"
        elif isinstance(msg, AIMessage):
            role = "assistant"
        elif isinstance(msg, HumanMessage):
            role = "user"
        else:
            role = "user"  # Default fallback
        
        messages.append({"role": role, "content": msg.content})
    
    try:
        # Use direct OpenAI client call instead of separate Flask API
        response = client.chat.completions.create(
            model="meta-llama/Llama-3.1-8B-Instruct",
            messages=messages,
            temperature=0.1,
            max_tokens=200
        )
        return response.choices[0].message.content
    
    except Exception as e:
        error_msg = str(e)
        if "401" in error_msg or "Invalid username or password" in error_msg:
            st.error("Authentication failed. Please check your Hugging Face API key:")
            st.error("1. Verify your API key is valid and active")
            st.error("2. Ensure you have access to the Hugging Face Router")
            st.error("3. Check if your API key has the necessary permissions")
            return "Authentication error: Please verify your Hugging Face API key is valid and has access to the router service."
        elif "404" in error_msg:
            st.error("Model not found. The Llama model may not be available.")
            return "Model error: The requested Llama model is not available."
        else:
            st.error(f"Error generating response: {error_msg}")
            return "Sorry, I encountered an error while generating a response. Please try again."



# ---------------- MAIN APP ------------------
def main():
    """Main Streamlit application logic."""
    init_page()
    init_messages()
    
    # Load the OpenAI client once and cache it
    client = select_llm()

    # Show messages (display all but the initial SystemMessage)
    display_messages = st.session_state.messages[1:]
    
    for msg in display_messages:
        role = "assistant" if isinstance(msg, AIMessage) else "user"
        with st.chat_message(role):
            st.markdown(msg.content)

    user_input = st.chat_input("Ask something...")

    if user_input:
        # 1. Append HumanMessage to state
        st.session_state.messages.append(HumanMessage(content=user_input))

        # 2. Re-display the new user message immediately
        with st.chat_message("user"):
            st.markdown(user_input)

        # 3. Generate response using the full history
        with st.chat_message("assistant"):
            with st.spinner("Llama (via API) is thinking..."):
                # Pass the complete list of messages and the client to the function
                answer = get_answer(client, st.session_state.messages)
            
            # Display the final answer
            st.markdown(answer)
        
        # 4. Append AIMessage to state
        st.session_state.messages.append(AIMessage(content=answer))

# Execute the main function
if __name__ == "__main__":
    main()