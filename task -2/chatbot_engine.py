# chatbot_engine.py
import spacy
from sklearn.metrics.pairwise import cosine_similarity
from dataset import FAQ_DATA

# Load the SpaCy model
nlp = spacy.load("en_core_web_md")

def preprocess_text(text):
    """Tokenizes, cleans, and lemmatizes text."""
    doc = nlp(text.lower())
    # Remove punctuation and stop words, then grab the base lemma string
    tokens = [token.lemma_ for token in doc if not token.is_punct and not token.is_stop]
    return " ".join(tokens)

def get_best_response(user_query, threshold=0.4):
    """
    Compares user query to FAQs using SpaCy vectors and Cosine Similarity.
    """
    clean_query = preprocess_text(user_query)
    query_vector = nlp(clean_query).vector.reshape(1, -1)
    
    best_match_idx = -1
    highest_similarity = -1.0
    
    for idx, item in enumerate(FAQ_DATA):
        clean_faq_question = preprocess_text(item["question"])
        faq_vector = nlp(clean_faq_question).vector.reshape(1, -1)
        
        # Calculate cosine similarity
        similarity = cosine_similarity(query_vector, faq_vector)[0][0]
        
        if similarity > highest_similarity:
            highest_similarity = similarity
            best_match_idx = idx
            
    if highest_similarity >= threshold and best_match_idx != -1:
        return FAQ_DATA[best_match_idx]["answer"]
    else:
        return "I'm sorry, I couldn't find an exact answer to that. Could you try rephrasing your question?"