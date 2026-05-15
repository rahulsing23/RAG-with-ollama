from src.data_loader import load_all_documents
from src.vectorstore import FaissVectorStore
from src.search import RAGSearch
from openai import OpenAI



# Example usage
if __name__ == "__main__":
    
    #docs = load_all_documents("data")
    store = FaissVectorStore("faiss_store")
    #store.build_from_documents(docs)
    store.load()
    #print(store.query("How is Deep Learning suitable for Big Data Analysis?", top_k=3))
    rag_search = RAGSearch()
    query = "How is Deep Learning suitable for Big Data Analysis"
    summary = rag_search.search_and_summarize(query, top_k=3)
    print("Summary:", summary)