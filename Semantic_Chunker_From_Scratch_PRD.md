# Product Requirements Document (PRD)

**Project Title:** Python Custom Chunking Engine (Semantic Chunker From Scratch)
**Category:** Python & Go - Advanced AI & Custom Engines
**Target Audience:** Machine Learning Engineers, NLP Researchers.

## 1. Executive Summary & Objective
Standard text chunking for RAG splits text by character count or double newlines. This often breaks paragraphs mid-thought. A Semantic Chunker splits text into sentences, calculates the embedding for each sentence, and groups adjacent sentences into chunks as long as their cosine similarity stays above a certain threshold (indicating they are discussing the same topic).

## 2. Core Features & Capabilities
- **Sentence Splitting:** Uses a basic heuristic to split documents into sentences.
- **Semantic Grouping:** Iterates through sentences, comparing the current sentence's embedding to the previous one to decide whether to append to the current chunk or start a new one.
- **Mock Embeddings:** Uses a mock embedding function to avoid API limits during testing.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Key Libraries:** `numpy`, `re`

### 3.1 Required Directory Structure
```text
Semantic_Chunker_From_Scratch/
├── Semantic_Chunker_From_Scratch_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   └── semantic_chunker.py
└── tests/
    └── test_semantic_chunker.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** NLP / Vector Search.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Initial setup for Semantic Chunker`.
  - **Commit 2:** Message: `Add sentence splitting and embedding mocks`.
  - **Commit 3:** Message: `Implement semantic cosine similarity chunking logic`.

## 5. Security & Edge Cases
- **Empty Strings:** The chunker must gracefully handle empty strings or documents with no valid sentences without throwing index errors.
