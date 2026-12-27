# Retrieval Evaluation

## Configuration

- Embedding model: all-MiniLM-L6-v2
- Vector database: Weaviate
- Chunk size: 400 characters
- Chunk overlap: 100 characters
- Retrieval method: Semantic Search
- Top-k: 5
- Distance threshold: 0.6

## Experiment Results

Two distance thresholds were evaluated: 0.5 and 0.6.

The threshold of 0.6 provided more complete context
for password recovery and refund-related questions.

Both thresholds successfully filtered out unrelated
queries about football, cooking, and geography.

## Hallucination Prevention

The pipeline uses two protection mechanisms:
- Distance threshold filtering.
- Context-based generation with strict prompt instructions.

Three unanswerable questions were tested successfully.

## Limitations

Semantic similarity does not guarantee answer availability.
Some retrieved chunks may contain irrelevant information.

Chunking configurations were not compared in this experiment.

## Conclusion

A threshold of 0.6 was selected based on qualitative
evaluation of the current knowledge base.