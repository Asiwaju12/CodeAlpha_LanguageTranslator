# Translation functions.
# If GOOGLE_API_KEY is set it uses the Google Cloud Translation API,
# if AZURE_TRANSLATOR_KEY is set it uses Microsoft Translator,
# otherwise it uses the free Google Translate through deep-translator.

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

# microsoft uses different codes for chinese
MS_CODES = {"zh-CN": "zh-Hans", "zh-TW": "zh-Hant"}


def google_cloud_translate(text, source, target, key):
    data = {"q": text, "target": target, "format": "text", "key": key}
    if source != "auto":
        data["source"] = source
    r = requests.post("https://translation.googleapis.com/language/translate/v2", data=data)
    r.raise_for_status()
    return r.json()["data"]["translations"][0]["translatedText"]


def microsoft_translate(text, source, target, key, region):
    params = {"api-version": "3.0", "to": MS_CODES.get(target, target)}
    if source != "auto":
        params["from"] = MS_CODES.get(source, source)
    headers = {"Ocp-Apim-Subscription-Key": key, "Ocp-Apim-Subscription-Region": region}
    r = requests.post("https://api.cognitive.microsofttranslator.com/translate",
                      params=params, headers=headers, json=[{"text": text}])
    r.raise_for_status()
    return r.json()[0]["translations"][0]["text"]


def translate(text, source, target):
    if source == target:
        return text
    if os.getenv("GOOGLE_API_KEY"):
        return google_cloud_translate(text, source, target, os.getenv("GOOGLE_API_KEY"))
    if os.getenv("AZURE_TRANSLATOR_KEY"):
        return microsoft_translate(text, source, target, os.getenv("AZURE_TRANSLATOR_KEY"),
                                   os.getenv("AZURE_TRANSLATOR_REGION", "global"))
    return GoogleTranslator(source=source, target=target).translate(text)
