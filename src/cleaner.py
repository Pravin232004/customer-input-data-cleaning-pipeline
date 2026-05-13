import re
import emoji
import contractions
import pandas as pd

from bs4 import BeautifulSoup
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize


stop_words = set(stopwords.words('english'))


def remove_html(text):

    soup = BeautifulSoup(text, "html.parser")

    return soup.get_text()


def remove_emojis(text):

    return emoji.replace_emoji(text, replace='')


def expand_contractions(text):

    return contractions.fix(text)


def normalize_repeated_chars(text):

    pattern = r'(.)\1{2,}'

    return re.sub(pattern, r'\1\1', text)


def remove_non_alpha(text):

    return re.sub(r'[^a-zA-Z\s]', '', text)


def to_lowercase(text):

    return text.lower()


def remove_stopwords(text):

    words = word_tokenize(text)

    filtered_words = [
        word for word in words
        if word not in stop_words
    ]

    return " ".join(filtered_words)


def clean_text(text):

    if pd.isnull(text):
        return ""

    text = str(text)

    text = remove_html(text)

    text = remove_emojis(text)

    text = expand_contractions(text)

    text = normalize_repeated_chars(text)

    text = remove_non_alpha(text)

    text = to_lowercase(text)

    text = remove_stopwords(text)

    text = re.sub(r'\s+', ' ', text).strip()

    return text