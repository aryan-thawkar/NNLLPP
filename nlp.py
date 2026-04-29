# 1
import string

# Sample text
text = "Hello! This is Aryan's NLP example. Let's learn text processing :)"

# Simple stopword list
stop_words = {
    "is", "this", "a", "an", "the", "and", "or", "in", "on", "at",
    "to", "for", "of", "with", "let", "lets"
}

# 1. Lowercasing
text_lower = text.lower()
print("Lowercase:", text_lower)

# 2. Remove punctuation
text_no_punct = text_lower.translate(str.maketrans('', '', string.punctuation))
print("No Punctuation:", text_no_punct)

# 3. Word Tokenization
tokens = text_no_punct.split()
print("Tokens:", tokens)

# 4. Stopword Removal
filtered_tokens = [word for word in tokens if word not in stop_words]
print("After Stopword Removal:", filtered_tokens)



# ---------------------------------------------------------------------------
# 2
import nltk
nltk.download('punkt')

from nltk.stem import PorterStemmer
from nltk.tokenize import word_tokenize

# Sample text
text = "running runs runner easily fairly studying studies"

# Tokenize
tokens = word_tokenize(text)

# Create stemmer
stemmer = PorterStemmer()

# Apply stemming
stemmed_words = [stemmer.stem(word) for word in tokens]

print("Original:", tokens)
print("Stemmed :", stemmed_words)

# ------------------------------------------------------------------------------
# 3 tokenizer
import nltk
nltk.download('punkt')

from nltk.tokenize import sent_tokenize

# Sample text
text = "Hello Aryan. This is NLP using NLTK! It is very easy to learn. Let's practice more."

# Sentence tokenization
sentences = sent_tokenize(text)

print(sentences)


# ---------------------------------------------------------------------------
# 4 stop word removal
import nltk
nltk.download('punkt')
nltk.download('stopwords')

from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords

# Sample text
text = "This is a simple example showing how to remove stop words from a sentence."

# Tokenize
words = word_tokenize(text)

# Load stopwords (English)
stop_words = set(stopwords.words('english'))

# Remove stopwords
filtered_words = [word for word in words if word.lower() not in stop_words]

# Convert back to text
filtered_text = " ".join(filtered_words)

# Output
print("Original Text:\n", text)
print("\nFiltered Text:\n", filtered_text)

#--------------------------------------------------------------------------
# 5 apply porter stemming
import nltk
nltk.download('punkt')

from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer

# Sample paragraph
paragraph = """
Natural Language Processing is amazing. It allows computers to understand human language.
Students are learning NLP techniques like tokenization, stemming, and classification.
"""

# 1. Lowercase (optional but common)
paragraph = paragraph.lower()

# 2. Tokenize into words
words = word_tokenize(paragraph)

# 3. Create stemmer
stemmer = PorterStemmer()

# 4. Apply stemming
stemmed_words = [stemmer.stem(word) for word in words]

print("Original Words:\n", words)
print("\nStemmed Words:\n", stemmed_words)


# -------------------------------------------------------------------
#6 
import nltk
nltk.download('punkt')
nltk.download('averaged_perceptron_tagger')

from nltk.tokenize import word_tokenize
from nltk import pos_tag

# Function to extract nouns and verbs
def extract_nouns_verbs(sentence):
    words = word_tokenize(sentence.lower())
    tagged = pos_tag(words)
    
    # Nouns: NN, NNS, NNP, NNPS | Verbs: VB, VBD, VBG, VBN, VBP, VBZ
    selected = [word for word, tag in tagged if tag.startswith('NN') or tag.startswith('VB')]
    return set(selected)

# Sentences
s1 = "The dog is running in the park"
s2 = "A dog runs in a garden"

# Extract important words
set1 = extract_nouns_verbs(s1)
set2 = extract_nouns_verbs(s2)

print("Sentence 1 keywords:", set1)
print("Sentence 2 keywords:", set2)

# Simple similarity (Jaccard similarity)
similarity = len(set1 & set2) / len(set1 | set2)

print("Similarity Score:", similarity)



#--------------------------------------------------------------------------
# 7 
import nltk
nltk.download('punkt')
nltk.download('averaged_perceptron_tagger')

from nltk.tokenize import word_tokenize
from nltk import pos_tag

# Sample paragraph
paragraph = """
Aryan is learning Natural Language Processing. He is building projects using Python and NLP techniques.
POS tagging helps in understanding the role of each word in a sentence.
"""

# 1. Tokenize into words
words = word_tokenize(paragraph)

# 2. Apply POS tagging
tagged_words = pos_tag(words)

# 3. Print results
for word, tag in tagged_words:
    print(f"{word} -> {tag}")



# --------------------------------------------------------------------------
# 8
import nltk
nltk.download('vader_lexicon')

from nltk.sentiment import SentimentIntensityAnalyzer

# Initialize analyzer
sia = SentimentIntensityAnalyzer()

# Multiple sentences
sentences = [
    "I love this product, it's amazing!",
    "This is the worst experience ever.",
    "The movie was okay, not great but not bad.",
    "Absolutely fantastic service!",
    "I am disappointed with the quality."
]

# Analyze each sentence
for sentence in sentences:
    score = sia.polarity_scores(sentence)
    
    # Classification based on compound score
    if score['compound'] >= 0.05:
        sentiment = "Positive"
    elif score['compound'] <= -0.05:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"
    
    print(f"Sentence: {sentence}")
    print(f"Scores: {score}")
    print(f"Sentiment: {sentiment}\n")