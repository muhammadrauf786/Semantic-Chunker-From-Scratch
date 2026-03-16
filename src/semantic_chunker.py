import re
import numpy as np
from typing import List, Tuple

class SemanticChunker:
    def __init__(self, threshold: float = 0.75):
        """
        Initializes the SemanticChunker with a given cosine similarity threshold.
        """
        self.threshold = threshold

    def _split_into_sentences(self, text: str) -> List[str]:
        """
        Splits text into sentences based on common punctuation.
        """
        if not text.strip():
            return []
        # Basic regex to split on sentence boundaries
        sentences = re.split(r'(?<=[.!?])\s+', text.strip())
        return [s.strip() for s in sentences if s.strip()]

    def _mock_embedding(self, text: str) -> np.ndarray:
        """
        Generates a mock embedding for a sentence based on its character codes
        to ensure deterministic but varying output for testing.
        """
        # A simple, deterministic mock embedding based on character content
        # Not a real semantic embedding, just for algorithmic testing.
        vec = np.zeros(10)
        for i, char in enumerate(text):
            vec[i % 10] += ord(char)
        # Normalize
        norm = np.linalg.norm(vec)
        if norm > 0:
            vec = vec / norm
        return vec

    def _cosine_similarity(self, vec1: np.ndarray, vec2: np.ndarray) -> float:
        """
        Calculates the cosine similarity between two vectors.
        """
        dot = np.dot(vec1, vec2)
        norm_a = np.linalg.norm(vec1)
        norm_b = np.linalg.norm(vec2)
        if norm_a == 0 or norm_b == 0:
            return 0.0
        return float(dot / (norm_a * norm_b))

    def chunk(self, text: str) -> List[str]:
        """
        Splits text into sentences and groups them into chunks based on semantic similarity.
        """
        sentences = self._split_into_sentences(text)
        if not sentences:
            return []

        chunks = []
        current_chunk = [sentences[0]]
        current_embedding = self._mock_embedding(sentences[0])

        for i in range(1, len(sentences)):
            next_sentence = sentences[i]
            next_embedding = self._mock_embedding(next_sentence)
            
            similarity = self._cosine_similarity(current_embedding, next_embedding)
            
            if similarity >= self.threshold:
                # Add to current chunk
                current_chunk.append(next_sentence)
                # Update current embedding to be a blend (or just use latest, but blending represents chunk better)
                current_embedding = (current_embedding + next_embedding) / 2
                current_embedding = current_embedding / np.linalg.norm(current_embedding)
            else:
                # Start new chunk
                chunks.append(" ".join(current_chunk))
                current_chunk = [next_sentence]
                current_embedding = next_embedding

        if current_chunk:
            chunks.append(" ".join(current_chunk))

        return chunks

if __name__ == "__main__":
    sample_text = (
        "The quick brown fox jumps over the lazy dog. "
        "It was a sunny day and the fox was feeling very energetic. "
        "Meanwhile, quantum physics deals with particles at a subatomic level. "
        "String theory attempts to reconcile quantum mechanics and general relativity."
    )
    
    print("Original Text:")
    print(sample_text)
    print("-" * 40)
    
    chunker = SemanticChunker(threshold=0.85)
    chunks = chunker.chunk(sample_text)
    
    print(f"Generated {len(chunks)} chunks:")
    for i, c in enumerate(chunks):
        print(f"Chunk {i+1}:\n{c}\n")
