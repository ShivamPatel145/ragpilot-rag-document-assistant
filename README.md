# ragpilot-rag-document-assistant

RAG assistant built with Streamlit and LangChain. It answers questions from a web URL or a PDF using local BM25 retrieval and a Gemini chat model.

## Features

- URL-based RAG
- PDF upload + RAG
- Gemini chat responses
- No OpenAI dependency for embeddings

## Setup

1. Clone the repo:

   ```bash
   git clone https://github.com/ShivamPatel145/ragpilot-rag-document-assistant.git
   cd ragpilot-rag-document-assistant
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Configure environment variables in a `.env` file:

   ```bash
   GOOGLE_API_KEY=your_gemini_key
   GEMINI_MODEL=gemini-2.5-flash
   ```

   `GEMINI_MODEL` is optional. If not set, it defaults to `gemini-2.5-flash`.

5. Run the app:

   ```bash
   streamlit run app.py
   ```

## Notes

- PDF uploads are saved to the local `data/` folder before processing.
- If you see dependency errors, reinstall with `pip install -r requirements.txt`.

## License

This project is licensed under the [MIT License](LICENSE).
