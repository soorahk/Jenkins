import pandas as pd
import string
import nltk
import warnings
import re
from collections import Counter

warnings.filterwarnings("ignore")

# Read the dataset
data = pd.read_csv("./Message_Spam_Detection/Cleaned_Dataset.csv", encoding='latin-1')
data.drop(['Unnamed: 0'], axis=1, inplace=True)

# Separate target variable (label) and features
labels = data['label'].values
texts = data['final_text'].values


# Preprocess the text data
def preprocess_text(text):
    # Remove punctuation and digits
    clean_text = ''.join([char for char in text if char not in string.punctuation and not char.isdigit()])

    # Tokenize and convert to lowercase
    tokens = re.split("\W+", clean_text.lower())

    # Remove stopwords
    stopwords = nltk.corpus.stopwords.words('english')
    tokens = [word for word in tokens if word not in stopwords]

    # Lemmatize words
    lemmatizer = nltk.WordNetLemmatizer()
    lemmatized_tokens = [lemmatizer.lemmatize(word) for word in tokens]

    return lemmatized_tokens


# Process all texts in the dataset
processed_texts = [preprocess_text(text) for text in texts]

# Create a word frequency dictionary for spam and non-spam messages
spam_words = Counter()
non_spam_words = Counter()

for i, tokens in enumerate(processed_texts):
    if labels[i] == 1:
        spam_words.update(tokens)
    else:
        non_spam_words.update(tokens)


# Function to predict if a message is spam based on word frequency
def predict_spam(input_text):
    tokens = preprocess_text(input_text)

    spam_score = sum(spam_words[word] for word in tokens)
    non_spam_score = sum(non_spam_words[word] for word in tokens)

    return "Spam" if spam_score > non_spam_score else "Not Spam"


# Get user input and make a prediction
user_input = input("Enter text: ")
result = predict_spam(user_input)
print(result)
