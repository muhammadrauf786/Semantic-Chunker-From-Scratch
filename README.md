# Semantic Chunker From Scratch: Semantic Chunking in Python

A small semantic chunker in Python, built from scratch. It splits text into sentences with a regex, embeds each sentence, compares cosine similarity against a running blended chunk embedding, and starts a new chunk when similarity falls below a threshold (default 0.75).

Full write-up: https://muhammadrauf.com/semantic-chunking-python-rag/

## Scope, read first

The embedding is a deterministic mock: character codes summed into ten buckets, normalised. Because every component is positive, similarities between English sentences compress into roughly 0.93 to 0.99, unrelated topics included. At the demo threshold of 0.85 the sample text (fox paragraph, then quantum physics) returns one chunk, and one of the six unit tests fails as published. The chunking loop is the real skeleton; replace the mock with a real embedding model before indexing anything.

## Features

- Regex sentence splitting on `.`, `!`, `?` followed by whitespace; empty input returns an empty list
- Cosine similarity with zero-norm guard
- Running blended chunk embedding: accepted sentences move the chunk representation halfway toward themselves
- One threshold parameter, no other configuration
- Python 3.9+, NumPy only at runtime

## Installation

```bash
git clone https://github.com/muhammadrauf786/Semantic-Chunker-From-Scratch.git
cd Semantic-Chunker-From-Scratch
pip install -r requirements.txt
python src/semantic_chunker.py
```

## Usage

Import `SemanticChunker` from `src.semantic_chunker`, construct it with a threshold, and call `chunk(text)` to get a list of chunk strings. Print related and unrelated sentence similarities before trusting any threshold with a real model.

## Testing

```bash
python -m unittest discover -s tests -v
```

Six tests: five pass (empty, single sentence, splitting, deterministic embedding, cosine), the chunking logic test fails because the mock merges everything at threshold 0.85. Verified by running on 2026-12-27.

## Limitations

- Mock embedding has no learned meaning: synonyms, word order, and topic are invisible
- Similarities compress near 0.93 to 0.99, so default and demo thresholds split almost nothing
- Abbreviations such as `Dr.` split wrongly; headings, lists, tables, and code are not handled
- No minimum or maximum chunk size, no token counting, no overlap, no chunk metadata
- Threshold never validated: negative, above 1, and NaN silently change behaviour
- `None` input raises `AttributeError`
- Running blend drifts, so gradual topic change can merge distinct sections

For production, use a real sentence embedding model, adaptive breakpoints (percentile or standard deviation), size guardrails, and retrieval evaluation with representative questions.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). A real embedding backend behind the same interface, with similarity probes in tests, is the cleanest first contribution.

## License

MIT License. See the `LICENSE` file for details. Copyright holder Shahzad Sial as stated in that file.

Maintainer: Muhammad Rauf. Related RAG and AI automation work: https://muhammadrauf.com/ai-solutions/
