# Language Translation Tool

Task 1 of my CodeAlpha AI internship.

A web app where you enter some text, choose the source and target language, and get the translation. Made with Flask and a translation API.

## Features

- Choose source and target language (35 languages), or let it detect the source language
- Swap button to switch the languages
- Copy button for the translated text
- Listen button (text to speech) using gTTS
- Character counter and Ctrl+Enter to translate

## Translation API

By default it uses Google Translate through the `deep-translator` library, which doesn't need an API key.

It can also use the official APIs if you set a key:

- Google Cloud Translation: set the `GOOGLE_API_KEY` environment variable
- Microsoft Translator: set `AZURE_TRANSLATOR_KEY` and `AZURE_TRANSLATOR_REGION`

## Files

- `app.py` - Flask server with the `/translate` and `/speak` routes
- `translator.py` - functions that call the translation APIs
- `templates/index.html` - the user interface

## How to run

```
pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:5000 in the browser.
