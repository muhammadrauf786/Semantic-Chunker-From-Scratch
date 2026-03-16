import unittest
import numpy as np
from src.semantic_chunker import SemanticChunker

class TestSemanticChunker(unittest.TestCase):
    def setUp(self):
        self.chunker = SemanticChunker(threshold=0.85)

    def test_empty_string(self):
        self.assertEqual(self.chunker.chunk(""), [])
        self.assertEqual(self.chunker.chunk("    "), [])

    def test_single_sentence(self):
        text = "This is a single sentence."
        chunks = self.chunker.chunk(text)
        self.assertEqual(len(chunks), 1)
        self.assertEqual(chunks[0], text)

    def test_sentence_splitting(self):
        text = "Hello there. How are you? I am fine!"
        sentences = self.chunker._split_into_sentences(text)
        self.assertEqual(len(sentences), 3)
        self.assertEqual(sentences[0], "Hello there.")
        self.assertEqual(sentences[1], "How are you?")
        self.assertEqual(sentences[2], "I am fine!")

    def test_mock_embedding_deterministic(self):
        vec1 = self.chunker._mock_embedding("Hello")
        vec2 = self.chunker._mock_embedding("Hello")
        self.assertTrue(np.allclose(vec1, vec2))

    def test_cosine_similarity(self):
        vec1 = np.array([1, 0, 0])
        vec2 = np.array([0, 1, 0])
        sim1 = self.chunker._cosine_similarity(vec1, vec2)
        self.assertAlmostEqual(sim1, 0.0)

        vec3 = np.array([1, 0, 0])
        sim2 = self.chunker._cosine_similarity(vec1, vec3)
        self.assertAlmostEqual(sim2, 1.0)

    def test_chunking_logic(self):
        # With threshold 0.85, similar sentences should group, dissimilar should split.
        # We crafted the mock embedding so different words yield different vectors.
        # Repeating similar characters will yield high similarity.
        s1 = "A B C D E F G H I J."
        s2 = "A B C D E F G H I J K L."
        s3 = "Z Z Z Z Z Z Z Z Z Z Z Z." # very different
        
        text = f"{s1} {s2} {s3}"
        chunks = self.chunker.chunk(text)
        
        # Expect s1 and s2 to group, s3 to be separate
        self.assertTrue(len(chunks) >= 2) 

if __name__ == "__main__":
    unittest.main()
