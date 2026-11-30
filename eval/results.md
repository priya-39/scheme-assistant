# RAG Project — Retrieval Evaluation

## 1. Project Configuration

- Embedding Model: paraphrase-multilingual-MiniLM-L12-v2
- Vector Database: FAISS
- Similarity Metric: Cosine Similarity
- PDFs: 9
- Chunk Overlap: 100

## 2. Chunk Size Experiment

| Test Question | Chunk 300 | Chunk 500 | Chunk 800 |
|---|---|---|---|
| PM-KISAN objective (English) | Pass | Pass | Pass |
| PMJDY objective (English) | Pass | Pass | Pass |
| PM-KISAN objective (Hindi) | Partial | Pass | Pass |
| PMJDY objective (Hindi) | Pass | Pass | Pass |
| PMAY eligibility | Partial | Partial | Partial |
| Sukanya eligibility (English) | Partial | Partial | Partial |
| PM-JAY benefits | Pass | Partial | Pass |
| PM-KISAN assistance amount | Fail | Fail | Fail |
| Sukanya maximum age (Hindi) | Pass | Partial | Pass |
| Capital of France (unrelated) | Low score | Low score | Low score |

## 3. Number of Chunks

| Chunk Size | Total Chunks |
|---|---:|
| 300 | 2499 |
| 500 | 1323 |
| 800 | 811 |

## 4. Important Observations

1. Chunk size 300 produced more chunks and sometimes retrieved relevant passages at lower ranks.
2. Chunk size 500 performed well on several English and Hindi questions but missed some exact answer passages.
3. Chunk size 800 retrieved the exact PM-JAY benefits and Sukanya age passages in the Top 3.
4. The PM-KISAN annual assistance question failed with all three chunk sizes when phrased as "maximum annual financial assistance".
5. Unrelated questions produced relatively low similarity scores.

## 5. PM-KISAN Query Wording Experiment

### Original English Query

Question: What is the maximum annual financial assistance provided under PM-KISAN?

Result: Failed. Correct PDF was not retrieved in Top 3.

### Rephrased English Query

Question: How much money does PM-KISAN provide to farmers per year?

Result: Passed.

- Correct PDF: RevisedPM-KISANOperationalGuidelines(English).pdf
- Rank: 1
- Similarity Score: 0.5483
- Page: 10
- Retrieved information: ₹6,000 per year in three instalments of ₹2,000 each.

### Hindi Query

Question: पीएम किसान योजना के तहत किसानों को हर साल कितनी राशि मिलती है?

Result: Passed.

- Correct PDF: RevisedPM-KISANOperationalGuidelines(English).pdf
- Rank: 1
- Similarity Score: 0.6189
- Page: 10
- Retrieved information: ₹6,000 per year in three instalments of ₹2,000 each.

## 6. Current Decision

Selected chunk size: 800

Reason:
- Fewer chunks than the other configurations.
- Retrieved important answer passages for PM-JAY and Sukanya.
- Good retrieval performance across the tested English and Hindi questions.

This is a provisional selection based on 10 test questions. Further evaluation is required.

## 7. Future Improvements

- Improve query wording and query preprocessing.
- Investigate retrieval failures for PM-KISAN and PMAY.
- Evaluate more unrelated questions.
- Experiment with paragraph-based chunking.
- Consider reranking retrieved passages.
- Develop a suitable similarity threshold after collecting more evaluation results.

## Day 4 – Final Retrieval Evaluation

Selected experimental chunk settings:
- Chunk size: 300
- Chunk overlap: 75
- Total chunks: 2244
- Top-k: 5
- Embedding model: paraphrase-multilingual-MiniLM-L12-v2
- Similarity threshold: 0.45

Evaluation:
- Relevant questions: 8
- Correct scheme in top 3: 8/8
- Answer-bearing passage in top 3: 6/8
- Unrelated questions rejected: 2/2

Issues identified:
1. Sukanya Hindi retrieval needs improvement.
2. PM-JAY English retrieval needs improvement.
3. Sukanya English exact answer appears at Rank 2.

Conclusion:
Chunk size 300 with overlap 75 is the best
experimental configuration so far.
Further retrieval improvements are required.

## Targeted Retrieval Improvement Tests

1. Sukanya Samriddhi Yojana (Hindi):
   - Exact opening-age passage retrieved at Rank 1.
   - Similarity score: 0.5959.
   - Source: SukanyaSamriddhiAccountSchemeRule.pdf, Page 1.

2. Ayushman Bharat PM-JAY (English):
   - Exact benefits passage retrieved at Rank 1.
   - Similarity score: 0.8553.
   - Source: 2022051067.pdf, Page 6.

Conclusion:
Both previously identified retrieval issues improved
by refining query wording. No chunking or code changes
were required.

## Day 4 – End-to-End Application Testing

Application startup: Successful
PDF chunks loaded: 2244
FAISS index: Successfully created
Source display: Successful

Retrieval tests:
- Sukanya Hindi: Correct source retrieved; exact passage Rank 3.
- PM-JAY English: Exact benefits passage Rank 1.
- PM-JAY similarity score: 0.8304.
- Irrelevant query: Correctly rejected.

Gemini generation:
- Sukanya query: 504 timeout.
- PM-JAY query: 429 quota exceeded.

Conclusion:
The retrieval pipeline and source display work correctly.
Gemini generation requires further testing after API
quota becomes available.