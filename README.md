# Basic Chat Bot

A Streamlit-based chatbot application that uses Hugging Face's Llama 3.1 model via API for conversational AI.

## Features

- Interactive chat interface using Streamlit
- Integration with Hugging Face's Llama 3.1-8B-Instruct model
- Conversation history management
- Option to run as standalone Streamlit app or with Flask API backend

## Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd chatbot
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up API key**
   - Copy `.env.template` to `.env`
   - Replace `your_actual_huggingface_api_key_here` with your actual Hugging Face API key
   - Or set the environment variable: `export HUGGINGFACE_API_KEY=your_key_here`

## Usage

### Option 1: Run Streamlit App (Recommended)
```bash
streamlit run app.py
```

### Option 2: Run with Flask API Backend
1. Start the Flask API server:
   ```bash
   python api.py
   ```
2. In another terminal, run the Streamlit app (modify app.py to use API endpoint)

## Project Structure

- `app.py` - Main Streamlit application
- `api.py` - Flask API server (optional backend)
- `requirements.txt` - Python dependencies
- `.env.template` - Environment variables template

## Security Notes

- Never commit API keys to version control
- Use environment variables or Streamlit secrets for production deployments
- The hardcoded API key in the code is for development only and should be removed in production

## Troubleshooting

- Ensure your Hugging Face API key is valid and has access to the router
- Check that all dependencies are installed correctly
- Verify network connectivity to the Hugging Face API

## License

This project is open source and available under the MIT License.
# Chat Bot Using Flask

A simple chatbot application built with Flask and Streamlit that uses Hugging Face's API to interact with Meta's Llama 3.1 model.

## Features

- **Flask API**: Backend API endpoint for chat functionality
- **Streamlit Frontend**: User-friendly web interface for chatting
- **Llama 3.1 Integration**: Powered by Meta's Llama 3.1-8B-Instruct model via Hugging Face Router
- **Environment Variable Support**: Secure API key management

## Prerequisites

- Python 3.7+
- Hugging Face API key (get from [here](https://huggingface.co/settings/tokens))

## Installation

1. Clone the repository:
```bash
git clone https://github.com/Premkumar499/chat_bot-_using_flask.git
cd chat_bot-_using_flask
```

2. Create a virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
cp .env.example .env
# Edit .env and add your HUGGINGFACE_API_KEY
```

## Usage

### Running the Flask API

```bash
python api.py
```

The API will be available at `http://localhost:5000/chat`

### Running the Streamlit App

```bash
streamlit run app.py
```

The web interface will open in your browser at `http://localhost:8501`

## API Endpoints

### POST `/chat`

Send a message to the chatbot.

**Request Body:**
```json
{
  "messages": [
    {
      "role": "user",
      "content": "Hello, how are you?"
    }
  ]
}
```

**Response:**
```json
{
  "reply": "I'm doing well, thank you for asking! How can I help you today?"
}
```

## Environment Variables

- `HUGGINGFACE_API_KEY`: Your Hugging Face API key (required)

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is open source and available under the [MIT License](LICENSE).
