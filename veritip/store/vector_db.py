import os
import json
import logging
import numpy as np
from typing import List, Tuple, Dict, Any
from veritip.config import settings

logger = logging.getLogger("veritip.vector_db")

# Fallback TF-IDF vector database implementation
class LocalVectorDB:
    def __init__(self, filepath: str = "vector_store.json"):
        self.filepath = filepath
        self.documents: Dict[str, str] = {}  # tip_id -> text
        self.load()

    def load(self):
        if os.path.exists(self.filepath):
            try:
                with open(self.filepath, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    self.documents = data.get("documents", {})
            except Exception:
                self.documents = {}
        else:
            self.documents = {}

    def save(self):
        try:
            with open(self.filepath, "w", encoding="utf-8") as f:
                json.dump({"documents": self.documents}, f, ensure_ascii=False, indent=2)
        except Exception as e:
            logger.error(f"Error saving vector store: {e}")

    def add_tip(self, tip_id: int, text: str):
        self.documents[str(tip_id)] = text
        self.save()

    def _tokenize(self, text: str) -> List[str]:
        import re
        return re.findall(r'\w+', text.lower())

    def _get_tf_vector(self, words: List[str], vocabulary: List[str]) -> np.ndarray:
        vector = np.zeros(len(vocabulary))
        for word in words:
            if word in vocabulary:
                idx = vocabulary.index(word)
                vector[idx] += 1
        return vector

    def search_similar(self, query: str, limit: int = 3) -> List[Tuple[int, float]]:
        if not self.documents:
            return []

        all_texts = list(self.documents.values()) + [query]
        all_tokenized = [self._tokenize(txt) for txt in all_texts]
        
        vocabulary = list(set([word for tokens in all_tokenized for word in tokens]))
        if not vocabulary:
            return []

        doc_vectors = []
        doc_ids = []
        for doc_id, text in self.documents.items():
            tokens = self._tokenize(text)
            vec = self._get_tf_vector(tokens, vocabulary)
            doc_vectors.append(vec)
            doc_ids.append(int(doc_id))

        query_tokens = self._tokenize(query)
        query_vec = self._get_tf_vector(query_tokens, vocabulary)

        results = []
        q_norm = np.linalg.norm(query_vec)
        if q_norm == 0:
            return [(d_id, 0.0) for d_id in doc_ids[:limit]]

        for doc_id, doc_vec in zip(doc_ids, doc_vectors):
            d_norm = np.linalg.norm(doc_vec)
            if d_norm == 0:
                similarity = 0.0
            else:
                similarity = float(np.dot(query_vec, doc_vec) / (q_norm * d_norm))
            results.append((doc_id, similarity))

        results.sort(key=lambda x: x[1], reverse=True)
        return results[:limit]

# ChromaDB adapter wrapper
class ChromaVectorDB:
    def __init__(self):
        self.chroma_client = None
        self.collection = None
        self.fallback_db = None
        
        try:
            import chromadb
            # Initialize persistent local Chroma client
            os.makedirs(settings.CHROMA_PERSIST_DIRECTORY, exist_ok=True)
            self.chroma_client = chromadb.PersistentClient(path=settings.CHROMA_PERSIST_DIRECTORY)
            self.collection = self.chroma_client.get_or_create_collection(name="stock_tips")
            logger.info("ChromaDB vector store initialized successfully.")
        except ImportError:
            logger.warning("chromadb library not found. Falling back to simple LocalVectorDB.")
            self.fallback_db = LocalVectorDB()
        except Exception as e:
            logger.error(f"Error initializing ChromaDB: {e}. Falling back to simple LocalVectorDB.")
            self.fallback_db = LocalVectorDB()

    def add_tip(self, tip_id: int, text: str):
        if self.fallback_db:
            self.fallback_db.add_tip(tip_id, text)
            return
            
        try:
            # ChromaDB expects string IDs
            self.collection.add(
                ids=[str(tip_id)],
                documents=[text]
            )
        except Exception as e:
            logger.error(f"Error adding tip to ChromaDB: {e}")

    def search_similar(self, query: str, limit: int = 3) -> List[Tuple[int, float]]:
        if self.fallback_db:
            return self.fallback_db.search_similar(query, limit)
            
        try:
            results = self.collection.query(
                query_texts=[query],
                n_results=limit
            )
            
            # Parse Chroma results
            # results format: {"ids": [["id1", "id2"]], "distances": [[d1, d2]], "documents": [["doc1", "doc2"]]}
            matches = []
            if results and "ids" in results and results["ids"]:
                ids = results["ids"][0]
                # Default Chroma distance metric is L2. 
                # Convert L2 distance to an approximate 0-1 similarity score: similarity = 1.0 / (1.0 + distance)
                distances = results.get("distances", [[]])[0]
                
                for idx, match_id in enumerate(ids):
                    distance = distances[idx] if idx < len(distances) else 1.0
                    similarity = float(round(1.0 / (1.0 + distance), 2))
                    matches.append((int(match_id), similarity))
                    
            return matches
        except Exception as e:
            logger.error(f"Error querying ChromaDB: {e}")
            return []

# Singleton instance
vector_db = ChromaVectorDB()
