"""
Simple Vector Store Service
Uses in-memory storage with numpy for similarity search (no external dependencies)
"""

import os
import numpy as np
from typing import List, Dict, Any, Optional
import json
import pickle


class VectorStore:
    """Simple vector store using numpy for similarity search"""
    
    def __init__(self, storage_path: str = "vector_store/simple_store.pkl"):
        """Initialize vector store"""
        self.storage_path = storage_path
        self.embedding_dimension = 384  # For all-MiniLM-L6-v2
        self.embeddings = []
        self.metadata = []
        
        # Load existing data if available
        self._load_data()
    
    def store_chunks(self, chunks: List[Dict[str, Any]], embeddings: List[np.ndarray]):
        """
        Store chunks and their embeddings
        
        Args:
            chunks: List of chunk dictionaries with metadata
            embeddings: List of numpy arrays containing embeddings
        """
        try:
            if not chunks:
                raise ValueError("No chunks provided")

            if len(chunks) != len(embeddings):
                raise ValueError(
                    f"Chunks/embeddings count mismatch: {len(chunks)} chunks, "
                    f"{len(embeddings)} embeddings"
                )
            
            # Clear existing data
            self.embeddings = []
            self.metadata = []
            
            # Store new data
            for chunk, embedding in zip(chunks, embeddings):
                # Convert embedding to numpy array if needed
                if isinstance(embedding, list):
                    embedding = np.array(embedding, dtype=np.float32)
                
                # Normalize embedding
                norm = np.linalg.norm(embedding)
                if norm > 0:
                    embedding = embedding / norm
                
                self.embeddings.append(embedding)
                self.metadata.append({
                    "text": chunk["text"],
                    "page_number": chunk["page_number"],
                    "chunk_id": chunk["chunk_id"]
                })
            
            # Save to disk
            self._save_data()
            
        except Exception as e:
            raise Exception(f"Error storing chunks: {str(e)}")
    
    def search(self, query_embedding: np.ndarray, top_k: int = 3) -> List[Dict[str, Any]]:
        """
        Search for most similar chunks using cosine similarity
        
        Args:
            query_embedding: Embedding of the query
            top_k: Number of top results to return
            
        Returns:
            List of similar chunks with metadata
        """
        try:
            if not self.embeddings:
                return []
            
            # Convert query embedding to numpy array if needed
            if isinstance(query_embedding, list):
                query_embedding = np.array(query_embedding, dtype=np.float32)
            
            # Normalize query embedding
            norm = np.linalg.norm(query_embedding)
            if norm > 0:
                query_embedding = query_embedding / norm
            
            # Calculate cosine similarities
            similarities = []
            for embedding in self.embeddings:
                similarity = np.dot(query_embedding, embedding)
                similarities.append(float(similarity))
            
            # Get top-k results
            top_indices = np.argsort(similarities)[::-1][:min(top_k, len(similarities))]
            
            results = []
            for idx in top_indices:
                if similarities[idx] > 0:  # Only return positive similarities
                    chunk_data = self.metadata[idx].copy()
                    chunk_data["similarity_score"] = similarities[idx]
                    results.append(chunk_data)
            
            return results
            
        except Exception as e:
            raise Exception(f"Error searching vector store: {str(e)}")
    
    def has_data(self) -> bool:
        """Check if vector store contains any data"""
        return len(self.embeddings) > 0
    
    def count(self) -> int:
        """Get count of documents in store"""
        return len(self.embeddings)
    
    def get_stats(self) -> Dict[str, Any]:
        """Get statistics about the vector store"""
        count = self.count()
        return {
            "total_chunks": count,
            "index_size_mb": round(count * self.embedding_dimension * 4 / (1024 * 1024), 2),
            "embedding_dimension": self.embedding_dimension
        }
    
    def clear_store(self):
        """Clear all stored data"""
        self.embeddings = []
        self.metadata = []
        self._delete_data()
    
    def _save_data(self):
        """Save embeddings and metadata to disk"""
        try:
            # Create directory if it doesn't exist
            os.makedirs(os.path.dirname(self.storage_path), exist_ok=True)
            
            # Save data
            data = {
                "embeddings": [emb.tolist() for emb in self.embeddings],
                "metadata": self.metadata
            }
            
            with open(self.storage_path, 'wb') as f:
                pickle.dump(data, f)
                
        except Exception as e:
            print(f"Warning: Could not save vector store: {str(e)}")
    
    def _load_data(self):
        """Load embeddings and metadata from disk"""
        try:
            if os.path.exists(self.storage_path):
                with open(self.storage_path, 'rb') as f:
                    data = pickle.load(f)
                
                self.embeddings = [np.array(emb, dtype=np.float32) for emb in data["embeddings"]]
                self.metadata = data["metadata"]
                    
        except Exception as e:
            # If loading fails, start fresh
            print(f"Warning: Could not load existing vector store: {str(e)}")
            self.embeddings = []
            self.metadata = []
    
    def _delete_data(self):
        """Delete stored data file"""
        try:
            if os.path.exists(self.storage_path):
                os.remove(self.storage_path)
        except Exception as e:
            print(f"Warning: Could not delete vector store file: {str(e)}")
