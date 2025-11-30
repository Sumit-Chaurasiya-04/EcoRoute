from sentence_transformers import SentenceTransformer, util
import os

# Lazy loading to keep app startup fast
model = None
corpus_embeddings = None
corpus_sentences = []

def load_knowledge_base():
    global model, corpus_embeddings, corpus_sentences
    
    # Load sample FAQ data
    data_path = os.path.join("data", "sample", "sustainability_faq.txt")
    if os.path.exists(data_path):
        with open(data_path, "r") as f:
            corpus_sentences = [line.strip() for line in f if line.strip()]
    else:
        corpus_sentences = ["Carbon tax is a fee on burning carbon-based fuels.", 
                            "Scope 3 emissions are indirect emissions in value chain."]

    # Load small efficient model (CPU friendly)
    model = SentenceTransformer('all-MiniLM-L6-v2')
    corpus_embeddings = model.encode(corpus_sentences, convert_to_tensor=True)

def semantic_search(query, top_k=2):
    global model
    if model is None:
        load_knowledge_base()
        
    query_embedding = model.encode(query, convert_to_tensor=True)
    cos_scores = util.cos_sim(query_embedding, corpus_embeddings)[0]
    top_results = list(zip(cos_scores, corpus_sentences))
    top_results.sort(key=lambda x: x[0], reverse=True)
    
    return top_results[:top_k]