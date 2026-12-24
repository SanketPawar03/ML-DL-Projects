from string import punctuation, digits
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import LancasterStemmer


def remove_punctuation_digit(data):
    new_data = ""
    for i in data:
        if i not in punctuation and i not in digits:
            new_data += i
    return new_data

def remove_stopword_stemming(data):
    new_sent = ""
    stopword_list = list(stopwords.words("english"))
    la = LancasterStemmer()
    for token in word_tokenize(data):
        if token not in stopword_list:
            new_sent += la.stem(token) + " "
    return new_sent.strip()

def nltk_text_cleaner(data):
    stopword_list = list(stopwords.words("english"))
    new_data = ""
    for i in data:
        if i not in punctuation and i not in digits:
            new_data += i
    la = LancasterStemmer() 
    new_sent = ""
    for token in word_tokenize(new_data):
        if token not in stopword_list:
            new_sent += la.stem(token) + " "
    return new_sent.strip()
