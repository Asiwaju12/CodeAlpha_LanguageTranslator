# Language Translation Tool

Task 1 of my CodeAlpha AI internship.

A simple web app for translating text between 35 languages. It is built with Flask and can use Google Translate, Google Cloud Translation, or Microsoft Translator.

## Features

- Choose a source and target language, or detect the source automatically
- Swap the selected languages
- Copy translated text
- Listen to text using text-to-speech
- Character counter and Ctrl+Enter shortcut
- Text input limited to 5,000 characters

## Translation services

By default, the app uses Google Translate through the `deep-translator` library and does not need an API key.

You can optionally configure an official service:

- Google Cloud Translation: set the `GOOGLE_API_KEY` environment variable
- Microsoft Translator: set `AZURE_TRANSLATOR_KEY` and `AZURE_TRANSLATOR_REGION`

If both keys are set, Google Cloud Translation is used first.

## Project files

- `app.py` - Flask app and its web routes
- `translator.py` - translation service functions
- `templates/index.html` - translator interface
- `requirements.txt` - Python dependencies

## Run locally

```bash
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000 in your browser.

Debug mode is off by default. Only enable it for local development by setting `FLASK_DEBUG=1`.
