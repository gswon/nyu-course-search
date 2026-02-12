from sentence_transformers import SentenceTransformer
import time

def test_embeddings():
    print("Loading model...")
    start = time.time()
    model = SentenceTransformer('all-MiniLM-L6-v2')
    print(f"Model loaded in {time.time() - start:.2f}s")
    
    sentences = ["This is an example sentence", "Each sentence is converted"]
    embeddings = model.encode(sentences)
    
    print(f"Embeddings shape: {embeddings.shape}")
    print("Success!")

if __name__ == "__main__":
    test_embeddings()
