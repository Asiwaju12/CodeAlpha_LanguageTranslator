# Translation functions.
# Uses Google Cloud or Microsoft Translator when configured, and otherwise
# falls back to Google Translate through deep-translator.

import os

import requests
from deep_translator import GoogleTranslator

LANGUAGES = {
    "Arabic": "ar", "Bengali": "bn", "Chinese (Simplified)": "zh-CN",
    "Chinese (Traditional)": "zh-TW", "Dutch": "nl", "English": "en", "French": "fr",
    "German": "de", "Greek": "el", "Gujarati": "gu", "Hindi": "hi", "Indonesian": "id",
    "Italian": "it", "Japanese": "ja", "Kannada": "kn", "Korean": "ko", "Malay": "ms",
    "Malayalam": "ml", "Marathi": "mr", "Nepali": "ne", "Persian": "fa", "Polish": "pl",
    "Portuguese": "pt", "Punjabi": "pa", "Russian": "ru", "Spanish": "es", "Swahili": "sw",
    "Swedish": "sv", "Tamil": "ta", "Telugu": "te", "Thai": "th", "Turkish": "tr",
    "Ukrainian": "uk", "Urdu": "ur", "Vietnamese": "vi",
}

MS_CODES = {"zh-CN": "zh-Hans", "zh-TW": "zh-Hant"}
REQUEST_TIMEOUT = (5, 20)


def google_cloud_translate(text, source, target, key):
    data = {"q": text, "target": target, "format": "text", "key": key}
    if source != "auto":
        data["source"] = source

    response = requests.post(
        "https://translation.googleapis.com/language/translate/v2",
        data=data,
        timeout=REQUEST_TIMEOUT,
    )
    response.raise_for_status()
    return response.json()["data"]["translations"][0]["translatedText"]


def microsoft_translate(text, source, target, key, region):
    params = {"api-version": "3.0", "to": MS_CODES.get(target, target)}
    if source != "auto":
        params["from"] = MS_CODES.get(source, source)

    headers = {
        "Ocp-Apim-Subscription-Key": key,
        "Ocp-Apim-Subscription-Region": region,
    }
    response = requests.post(
        "https://api.cognitive.microsofttranslator.com/translate",
        params=params,
        headers=headers,
        json=[{"text": text}],
        timeout=REQUEST_TIMEOUT,
    )
    response.raise_for_status()
    return response.json()[0]["translations"][0]["text"]


def translate(text, source, target):
    supported_codes = set(LANGUAGES.values())
    if source != "auto" and source not in supported_codes:
        raise ValueError("Unsupported source language")
    if target not in supported_codes:
        raise ValueError("Unsupported target language")
    if source == target:
        return text

    google_key = os.getenv("GOOGLE_API_KEY")
    if google_key:
        return google_cloud_translate(text, source, target, google_key)

    azure_key = os.getenv("AZURE_TRANSLATOR_KEY")
    if azure_key:
        return microsoft_translate(
            text,
            source,
            target,
            azure_key,
            os.getenv("AZURE_TRANSLATOR_REGION", "global"),
        )

    return GoogleTranslator(source=source, target=target).translate(text)
