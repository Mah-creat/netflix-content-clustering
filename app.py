import re
import joblib
import nltk
import pandas as pd
import streamlit as st
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from sklearn.preprocessing import Normalizer

nltk.download('stopwords', quiet=True)
nltk.download('wordnet', quiet=True)
STOP_WORDS = set(stopwords.words('english'))
lemmatizer = WordNetLemmatizer()


def clean_text(text):
    """Clean text in a similar way to the notebook."""
    text = re.sub(r'[^\w\s]', ' ', text.lower())
    text = re.sub(r'\w*\d\w*', ' ', text)
    return ' '.join(lemmatizer.lemmatize(w) for w in text.split() if w not in STOP_WORDS)


def to_vectors(texts, model):
    """Turn cleaned text into reduced, normalized numbers."""
    tfidf = model['tfidf'].transform(texts)
    return Normalizer().fit_transform(model['svd'].transform(tfidf))


@st.cache_resource
def load_files():
    """Load the model and data once."""
    model = joblib.load('netflix_kmeans_model.joblib')
    data = pd.read_csv('netflix_clusters.csv')
    texts = (data['description'] + ' ' + data['listed_in']).apply(clean_text)
    return model, data, to_vectors(texts, model)


model, data, vectors = load_files()

st.title('Netflix Content Finder')
query = st.text_input('Describe what you want to watch', 'funny Christmas movie for family')

if st.button('Find titles'):
    cleaned = clean_text(query)
    if model['tfidf'].transform([cleaned]).nnz == 0:
        st.warning('Please try different or more detailed words.')
    else:
        query_vector = to_vectors([cleaned], model)
        cluster = model['kmeans'].predict(query_vector)[0]
        data['match'] = vectors @ query_vector[0]
        results = data[data['kmeans_cluster'] == cluster].nlargest(10, 'match')
        st.subheader(f'Closest titles (cluster {cluster})')
        st.dataframe(results[['title', 'type', 'listed_in', 'description']], hide_index=True)