# Government Scheme Assistant — Retrieval Evaluation

## 1. Project Configuration

- Embedding Model: `paraphrase-multilingual-MiniLM-L12-v2`
- Vector Database: FAISS
- Similarity Metric: Cosine Similarity
- Source Documents: 9 PDFs
- Selected Chunk Size: 300
- Chunk Overlap: 75
- Total Chunks: 2,244
- Top-K: 5
- Similarity Threshold: 0.45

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
| 300 | 2,499 |
| 500 | 1,323 |
| 800 | 811 |

*Note: These counts belong to the earlier chunk-size experiments. The final 300/75 configuration generated 2,244 chunks.*

## 4. Important Observations

1. Chunk size 300 produced more chunks and sometimes retrieved relevant passages at lower ranks.
2. Chunk size 500 performed well on several English and Hindi questions but missed some exact answer passages.
3. Chunk size 800 retrieved the exact PM-JAY benefits and Sukanya age passages in the Top 3.
4. The PM-KISAN annual assistance question initially failed with all three chunk sizes when phrased as "maximum annual financial assistance".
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

## 6. Final Chunk Configuration

Selected configuration:

- Chunk Size: 300
- Chunk Overlap: 75
- Total Chunks: 2,244
- Top-K: 5
- Embedding Model: paraphrase-multilingual-MiniLM-L12-v2
- Similarity Threshold: 0.45

Reason for selection:

- Good retrieval performance across English and Hindi questions.
- Relevant answer passages retrieved for most tested questions.
- Smaller chunks provide more focused contextual passages.
- Suitable performance with the current document collection.

This is an experimental selection based on the available evaluation questions, not a claim of universally optimal chunking.

## 7. Initial Retrieval Evaluation

Evaluation summary:

- Relevant questions: 8
- Correct scheme in Top 3: 8/8
- Answer-bearing passage in Top 3: 6/8
- Unrelated questions rejected: 2/2

Issues identified:

1. Sukanya Hindi retrieval needed improvement.
2. PM-JAY English retrieval needed improvement.
3. Sukanya English exact answer appeared at Rank 2.

## 8. Targeted Retrieval Improvement Tests

### 8.1 Sukanya Samriddhi Yojana — Hindi

- Exact opening-age passage retrieved at Rank 1.
- Similarity Score: 0.5959.
- Source: SukanyaSamriddhiAccountSchemeRule.pdf
- Page: 1.

### 8.2 Ayushman Bharat PM-JAY — English

- Exact benefits passage retrieved at Rank 1.
- Similarity Score: 0.8553.
- Source: 2022051067.pdf
- Page: 6.

Both previously identified retrieval issues improved by refining query wording. No chunking or code changes were required for these targeted retrieval tests.

## 9. End-to-End Application Testing

The Streamlit application was tested with English and Hindi questions.

### Application checks

- Application startup: Successful.
- PDF chunks loaded: 2,244.
- FAISS index: Successfully created.
- Source display: Successful.
- Gemini answer generation: Successful in the latest tests.

### 9.1 PM-JAY — English

Question: What is the free hospitalization coverage provided under PM-JAY per entitled family per year?

- Similarity Score: 0.8379.
- Correct scheme: Ayushman Bharat PM-JAY.
- Correct passage: Rank 1.
- Source: 2022051067.pdf
- Page: 6.
- Generated answer: Up to ₹5,00,000 per entitled family per year.

Result: Passed.

### 9.2 Sukanya Samriddhi Yojana — Hindi

Question: सुकन्या समृद्धि योजना में खाता खोलने के लिए बालिका की अधिकतम आयु क्या होनी चाहिए?

- Similarity Score: 0.5935.
- Correct scheme: Sukanya Samriddhi Yojana.
- Exact answer passage: Rank 3.
- Source: SukanyaSamriddhiAccountSchemeRule.pdf
- Page: 1.
- Generated answer: The girl child must not have attained the age of 10 years on the date of opening the account.

Result: Passed. The correct passage was retrieved, although its ranking can still be improved.

### 9.3 Irrelevant Question Rejection

Question: Who is the current Prime Minister of Japan?

- Similarity Score: 0.4142.
- Similarity Threshold: 0.45.
- Result: Question rejected.
- Application response: "I could not find this information in the available documents."

Result: Passed. The system did not generate an unsupported answer.

### 9.4 PM-KISAN — Hindi

Question: पीएम किसान योजना के तहत किसानों को हर साल कितनी राशि मिलती है?

- Similarity Score: 0.7340.
- Correct scheme: PM-KISAN.
- Correct passage: Rank 1.
- Source: RevisedPM-KISANOperationalGuidelines(English).pdf
- Page: 2.
- Generated answer: ₹6,000 annually in three instalments of ₹2,000 each.

Result: Passed.

### 9.5 PMAY Urban 2.0 — English

Question: What is the main objective of PMAY Urban 2.0?

- Similarity Score: 0.6837.
- Correct scheme: PMAY Urban 2.0.
- Correct passage: Rank 1.
- Source: Operational-Guidelines-of-PMAY-U-2.pdf
- Page: 15.
- Generated answer: The Housing for All Mission for urban areas, providing Central Assistance to eligible beneficiaries, households and implementing agencies.

Result: Passed.

## 10. End-to-End Testing Summary

| Test Case | Similarity Score | Result |
|---|---:|---|
| PM-JAY English | 0.8379 | Pass |
| Sukanya Hindi | 0.5935 | Pass |
| Japan PM (unrelated) | 0.4142 | Pass — rejected |
| PM-KISAN Hindi | 0.7340 | Pass |
| PMAY Urban 2.0 English | 0.6837 | Pass |

- Relevant end-to-end questions: 4/4 passed.
- Unrelated question rejection: 1/1 passed.
- Total end-to-end tests: 5/5 passed.

Note: These are functional test results from the tested questions, not a statistically representative accuracy estimate.

## 11. Gemini API Testing and Limitations

During earlier testing, Gemini API returned:

- HTTP 504: Deadline exceeded / request timeout.
- HTTP 429: Free-tier daily request quota exceeded.

During the latest end-to-end tests, Gemini successfully generated answers for PM-JAY, Sukanya, PM-KISAN and PMAY Urban 2.0.

Remaining limitations:

1. Gemini generation depends on API availability and quota.
2. Sukanya Hindi exact passage ranking can be improved.
3. PM-JAY general queries may retrieve less relevant passages unless phrased clearly.
4. Evaluation currently uses a relatively small set of manually prepared questions.

## 12. Future Improvements

- Improve Hindi query preprocessing and retrieval ranking.
- Investigate passage ranking for Sukanya Hindi questions.
- Experiment with paragraph-based chunking.
- Consider reranking retrieved passages.
- Evaluate additional government schemes and documents.
- Test more unrelated and ambiguous questions.
- Improve API error handling for quota limits and request timeouts.
- Expand the evaluation dataset and measure retrieval precision and recall.

## 13. Final Conclusion

The Government Scheme Assistant successfully implements a multilingual Retrieval-Augmented Generation pipeline using FAISS, Sentence Transformers and the Gemini API.

The application can retrieve relevant information from government scheme PDFs, display source documents and generate answers in English and Hindi.

The latest end-to-end tests successfully covered PM-JAY, Sukanya Samriddhi Yojana, PM-KISAN and PMAY Urban 2.0, along with an unrelated-question rejection test.

The selected chunk configuration is 300 tokens with 75-token overlap, producing 2,244 chunks.

The system is functionally working for the tested scenarios. Further improvements can focus on retrieval ranking, broader evaluation and API reliability.

---

## 14. Additional Hindi Retrieval Evaluation — 13 December 2026

### Evaluation Setup

Five Hindi/mixed-language questions were tested using the existing retrieval pipeline.

- Embedding Model: `paraphrase-multilingual-MiniLM-L12-v2`
- Vector Database: FAISS
- Similarity Metric: Cosine Similarity
- Total Chunks: 2,244
- Top-K: 3
- Similarity Threshold for comparison: 0.45

### Results

| Scheme | Best Similarity Score | Correct Scheme in Top 3 |
|---|---:|---|
| PM-KISAN | 0.7340 | Pass |
| Sukanya Samriddhi | 0.6400 | Pass |
| PM-JAY | 0.6866 | Pass |
| PMJDY | 0.6930 | Pass |
| PMAY Urban 2.0 | 0.6955 | Pass |

- Correct scheme retrieved: 5/5.
- All five queries scored above the 0.45 threshold.
- The Sukanya opening-age passage appeared at Rank 2.
- The PM-JAY coverage passage appeared at Rank 1.
- The PMAY eligibility query retrieved the correct scheme, but the Top 3 did not clearly contain the exact eligibility passage.

### Unrelated Query Comparison

| Question | Best Similarity Score | Threshold Comparison |
|---|---:|---|
| Who is the Prime Minister of Japan? | 0.4156 | Below 0.45 |
| What is the capital of France? | 0.3069 | Below 0.45 |

Both unrelated queries scored below the current threshold.

### Observations and Limitations

1. All five Hindi/mixed-language queries retrieved the correct scheme within the Top 3.
2. The lowest Hindi similarity score was 0.6400, above the current threshold.
3. Correct scheme retrieval does not guarantee that the exact answer-bearing passage is ranked first.
4. The evaluation script measures retrieval scores; threshold rejection is applied separately in the Streamlit application.
5. This is a small manually prepared evaluation set and does not establish statistically representative accuracy or an optimal threshold.

### Threshold Decision

The existing similarity threshold of 0.45 is retained.

The tested Hindi queries scored above the threshold, while the two unrelated queries scored below it. Further testing with more relevant, ambiguous and unrelated questions is required before considering threshold optimization.
