# Semantic Chunker From Scratch

![License](https://img.shields.io/badge/license-MIT-blue.svg)

This repository implements a **Semantic Chunker** from scratch in Python. Unlike traditional chunkers that split text based on a fixed character count (which can interrupt sentences or thoughts), this tool splits text by semantic meaning. It calculates sentence-level embeddings and groups them into chunks as long as their cosine similarity exceeds a specific threshold.

> **White-Hat Educational Disclaimer:** This educational tool is created to demonstrate algorithmic parsing and vector math (cosine similarity). It complies fully with GitHub's Terms of Service and Community Guidelines. 

## Features
- **Sentence Splitting:** Uses regex heuristics to gracefully break documents into sentences.
- **Semantic Grouping:** Sequentially compares the mock embedding of sentences and calculates their cosine similarity. 
- **Mock Embeddings:** Includes a mock deterministic embedding generator to prevent reliance on external API limits during local testing.
- **Edge-Case Resilient:** Capable of handling empty inputs, single sentences, and non-standard spacing without crashing.

## Setup
1. Clone the repository.
2. Ensure you have Python 3.9+ installed.
3. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage
To test the semantic chunking engine with the included sample text:
```bash
python src/semantic_chunker.py
```

To run the test suite:
```bash
pytest tests/
```

## License
MIT License. See the `LICENSE` file for details.
