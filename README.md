# 🇮🇳 AI-Powered Indian IPO Research & Analytics Platform

An AI-powered local research and analytics platform for analyzing Indian Initial Public Offerings (IPOs) using structured financial/market data, IPO documents, statistical analysis, vector search, and Retrieval-Augmented Generation (RAG).

The system is designed to answer questions about IPOs, identify historical patterns, analyze financial and subscription data, retrieve information from IPO documents, and provide evidence-based answers using a locally running Large Language Model (LLM).

---

## 1. Project Objective

Build a complete IPO research system combining:

- Data Engineering
- Data Analysis
- Machine Learning
- Retrieval-Augmented Generation (RAG)
- Natural-language querying
- Local LLM inference
- Vector search
- Statistical analysis
- API development
- Software engineering
- Containerization

Example questions:

### Structured

> What was the listing gain of Company X?

> Which IPO had the highest subscription in 2024?

### Document / RAG

> What are the major risks mentioned in Company X's RHP?

> What competitive advantages does the company mention?

### Analytics

> Does higher QIB subscription correlate with higher listing gains?

> Which sectors have historically generated the highest listing gains?

### Hybrid

> Why did Company X perform poorly despite strong subscription?

> Compare Company X with similar IPOs based on valuation, subscription and listing performance.

---

# 2. Core Design Principle

This is NOT simply:

    PDF → Embeddings → LLM → Answer

The system combines three information layers:

1. Structured IPO Data
2. Unstructured IPO Documents
3. Derived Analytics

Each question should be processed by the most appropriate route.

### Structured data

Use:

    PostgreSQL + SQL

for:

- IPO details
- Issue price
- Listing price
- Issue size
- Subscription data
- Financial metrics
- Valuation
- Historical performance

### Unstructured documents

Use:

    PyMuPDF
    Sentence Transformers
    FAISS
    Ollama

for:

- RHP
- DRHP
- Prospectus
- Risk factors
- Business information
- Management discussion
- Industry information
- Promoter information
- Legal proceedings
- Objects of the issue

### Analytics

Use:

    Python
    Pandas
    NumPy
    Scikit-learn

for:

- Correlation
- Regression
- Statistical analysis
- Feature engineering
- Sector comparisons
- Subscription analysis
- Performance analysis

---

# 3. High-Level Architecture

```text
                         ┌──────────────────────┐
                         │     DATA SOURCES     │
                         │                      │
                         │ SEBI / NSE / BSE /   │
                         │ Company Disclosures  │
                         └──────────┬───────────┘
                                    │
                                    ▼
                           ┌─────────────────┐
                           │ Python Ingestion│
                           │      / ETL      │
                           └────────┬────────┘
                                    │
                    ┌───────────────┴────────────────┐
                    │                                │
                    ▼                                ▼
          ┌──────────────────┐             ┌──────────────────┐
          │ Structured Data  │             │ IPO Documents    │
          │                  │             │                  │
          │ CSV / Parquet    │             │ PDF / Documents  │
          └────────┬─────────┘             └────────┬─────────┘
                   │                                │
                   ▼                                ▼
          ┌──────────────────┐             ┌──────────────────┐
          │   PostgreSQL     │             │     PyMuPDF      │
          │                  │             │                  │
          │ IPO tables       │             │ Text extraction  │
          └────────┬─────────┘             └────────┬─────────┘
                   │                                │
                   │                                ▼
                   │                       ┌──────────────────┐
                   │                       │ Structure-aware  │
                   │                       │ Chunking         │
                   │                       └────────┬─────────┘
                   │                                │
                   │                                ▼
                   │                       ┌──────────────────┐
                   │                       │ Embeddings       │
                   │                       │ Sentence         │
                   │                       │ Transformers     │
                   │                       └────────┬─────────┘
                   │                                │
                   │                                ▼
                   │                       ┌──────────────────┐
                   │                       │      FAISS       │
                   │                       │ Vector Search    │
                   │                       └────────┬─────────┘
                   │                                │
                   └───────────────┬────────────────┘
                                   ▼
                           ┌─────────────────┐
                           │  QUERY ROUTER   │
                           └────────┬────────┘
                                    │
                 ┌──────────────────┼──────────────────┐
                 │                  │                  │
                 ▼                  ▼                  ▼
             ┌────────┐        ┌────────┐       ┌────────────┐
             │  SQL   │        │  RAG   │       │ Analytics  │
             └───┬────┘        └───┬────┘       └─────┬──────┘
                 │                 │                  │
                 └─────────────────┼──────────────────┘
                                   ▼
                           ┌─────────────────┐
                           │   Local LLM     │
                           │     Ollama      │
                           └────────┬────────┘
                                    │
                                    ▼
                           ┌─────────────────┐
                           │ Answer +        │
                           │ Evidence +      │
                           │ Calculations +  │
                           │ Sources         │
                           └────────┬────────┘
                                    │
                                    ▼
                           ┌─────────────────┐
                           │    Streamlit    │
                           │       UI        │
                           └─────────────────┘
```

---

# 4. Local & Zero-Cost Architecture

The initial version runs completely locally.

There will be:

- No paid LLM API
- No paid embedding API
- No cloud vector database
- No AWS infrastructure
- No paid hosting
- No paid database
- No paid RAG service

Requirements:

- Local computer
- Internet for downloading public data/documents and open-source models
- Disk space
- RAM/CPU/GPU depending on the local LLM

---

# 5. Technology Stack

## Programming

- Python

## Data Processing

- Pandas
- NumPy

## Database

- PostgreSQL
- SQL

## Document Processing

- PyMuPDF

## Embeddings

- Sentence Transformers

## Vector Search

- FAISS

## LLM

- Ollama
- Open-source local LLM

## Machine Learning

- Scikit-learn
- PyTorch if required later

## Backend

- FastAPI

## Frontend

- Streamlit

## Containerization

- Docker
- Docker Compose

## Version Control

- Git
- GitHub

## Testing

- Pytest

---

# 6. Data Sources

The system should prioritize primary and official sources.

## Tier 1 — Official Regulatory Sources

### SEBI

Primary source for:

- DRHP
- RHP
- Prospectus
- Public issue filings
- IPO-related documents

SEBI should be the primary source for the document/RAG layer.

## Tier 2 — Stock Exchanges

### NSE

Potential data:

- IPO issue information
- Listing information
- Exchange-related information

### BSE

Potential data:

- IPO issue information
- Listing information
- Exchange-related information

## Tier 3 — Company Disclosures

Potential data:

- Annual reports
- Investor presentations
- Financial statements
- Corporate announcements

---

# 7. Data Strategy

The project maintains two major data categories.

## 7.1 Structured Data

### IPO Master

```text
ipo_id
company_name
sector
ipo_type
issue_size
price_band_low
price_band_high
issue_price
listing_date
exchange
```

### Subscription

```text
ipo_id
qib_subscription
nii_subscription
retail_subscription
employee_subscription
total_subscription
```

### Financials

```text
ipo_id
revenue
revenue_growth
profit
profit_growth
ebitda
ebitda_margin
net_margin
eps
roe
roce
debt
debt_equity
```

### Valuation

```text
ipo_id
pe_ratio
pb_ratio
sector_pe
```

### Performance

```text
ipo_id
listing_price
listing_gain
day_1_return
week_1_return
month_1_return
three_month_return
six_month_return
```

---

# 8. Derived Features

## Subscription

```text
total_subscription
qib_ratio
nii_ratio
retail_ratio
```

## Issue Structure

```text
fresh_issue_ratio
ofs_ratio
```

## Financial

```text
revenue_growth
profit_growth
ebitda_margin
net_margin
roe
roce
debt_equity
```

## Valuation

```text
pe_ratio
pb_ratio
pe_premium_to_sector
```

## Performance

```text
listing_gain
day_1_return
week_1_return
month_1_return
three_month_return
six_month_return
```

---

# 9. Document Processing Pipeline

```text
PDF
 ↓
Document Validation
 ↓
PyMuPDF
 ↓
Text Extraction
 ↓
Cleaning
 ↓
Section Detection
 ↓
Structure-aware Chunking
 ↓
Metadata Creation
 ↓
Embedding Generation
 ↓
FAISS Index
```

---

# 10. Document Metadata

Every chunk should contain metadata.

```text
chunk_id
ipo_id
company_name
document_id
document_type
document_version
section
subsection
page_number
source_url
document_date
content
```

Example:

```text
chunk_id: 10234
ipo_id: IPO_001
company_name: Example Company
document_type: RHP
section: Risk Factors
page_number: 42
source_url: official source
content: "......"
```

Metadata is essential for:

- Filtering
- Debugging
- Retrieval
- Citations
- Source tracing

---

# 11. FAISS

FAISS is the local vector search engine.

```text
Document Chunk
      ↓
Embedding Model
      ↓
Vector
      ↓
FAISS Index
      ↓
Similarity Search
      ↓
Top-K Chunks
```

FAISS is used instead of a hosted vector database to keep the project free and local.

## FAISS Metadata Mapping

FAISS stores/searches vectors, while application metadata is maintained separately.

```text
FAISS

Vector ID
   124
   587
   902
```

Metadata mapping:

```text
124 → IPO_001 → RHP → Risk Factors → Page 42
587 → IPO_003 → DRHP → Business → Page 71
902 → IPO_007 → Prospectus → Financials → Page 105
```

Every retrieved vector should be traceable to:

```text
IPO
 ↓
Document
 ↓
Section
 ↓
Page
 ↓
Source URL
```

---

# 12. Query Router

The Query Router decides which processing path should handle a user question.

The four main routes are:

```text
SQL
RAG
ANALYTICS
HYBRID
```

## 12.1 Route 1 — SQL

Use SQL for exact structured facts and deterministic database operations.

Example:

> What was the listing gain of Company X?

```text
Question
 ↓
Router
 ↓
SQL
 ↓
PostgreSQL
 ↓
Result
```

---

## 12.2 Route 2 — RAG

Use RAG for information contained primarily in documents.

Example:

> What are the major risks mentioned in Company X's RHP?

```text
Question
 ↓
Router
 ↓
Embedding
 ↓
FAISS
 ↓
Top-K Chunks
 ↓
Ollama
 ↓
Answer + Sources
```

---

## 12.3 Route 3 — Analytics

Use analytics for statistical, comparative, or derived questions.

Example:

> Does QIB subscription correlate with listing gains?

```text
Question
 ↓
Router
 ↓
SQL / Pandas
 ↓
Statistical Analysis
 ↓
Result
 ↓
Ollama
 ↓
Explanation
```

---

## 12.4 Route 4 — Hybrid

Use Hybrid when the question needs structured data + documents + analysis.

Example:

> Why did Company X perform poorly despite strong subscription?

```text
Question
 ↓
Router
 ↓
 ┌──────────────┬───────────────┐
 │              │               │
SQL            RAG          Analytics
 │              │               │
 └──────────────┴───────────────┘
                ↓
           Evidence Fusion
                ↓
             Ollama
                ↓
        Final Answer + Sources
```

---

# 13. Efficient Query Routing Strategy

The router should NOT send every question to an LLM.

A better design is a layered routing system.

```text
                    USER QUERY
                        │
                        ▼
                Query Normalization
                        │
                        ▼
                Entity Extraction
              (IPO / company / sector)
                        │
                        ▼
              Deterministic Rules
                        │
             ┌──────────┼──────────┐
             │          │          │
             ▼          ▼          ▼
            SQL        RAG      Analytics
             │          │          │
             └──────────┼──────────┘
                        │
                        ▼
                  Hybrid Check
                        │
                        ▼
                   Evidence
                        │
                        ▼
                 Local LLM
```

## Step 1 — Normalize the query

Clean:

- Extra spaces
- Company-name variations
- Common abbreviations
- Case differences

Example:

```text
"what was ABC ltd listing gain?"
```

becomes:

```text
company = ABC Ltd
intent = listing_gain
```

## Step 2 — Extract entities

Identify:

- Company
- IPO
- Sector
- Year
- Metric
- Date range

Example:

```text
"Compare QIB subscription of technology IPOs in 2024"

Entities:
sector = technology
year = 2024
metric = QIB subscription
operation = comparison
```

## Step 3 — Deterministic intent detection

Initially use rules/keywords rather than an LLM.

Examples:

```text
listing gain
issue price
subscription
revenue
profit
PE
ROE
```

→ likely SQL/Analytics

```text
risk
promoter
customer
business model
competitive advantage
legal proceedings
```

→ likely RAG

```text
correlation
trend
average
relationship
compare
distribution
predict
```

→ likely Analytics

## Step 4 — Hybrid detection

Some questions need multiple routes.

Example:

> Why did Company X have a weak listing despite 20x subscription?

This requires:

```text
SQL → subscription + listing performance
RAG → company risks/business/valuation context
Analytics → historical comparison
```

Therefore:

```text
Route = HYBRID
```

---

# 14. More Efficient Router — Two-Stage Design

For a more robust version, use:

```text
Stage 1
Cheap deterministic router
        ↓
High-confidence route?
        │
     YES│       NO
        ▼        ▼
      Execute   Stage 2
               Small local
               classifier
                   ↓
             SQL/RAG/Analytics/
             Hybrid
```

This prevents unnecessary LLM calls.

### Stage 1

Use:

- Keyword rules
- SQL schema matching
- Entity detection
- Query patterns
- Required-operation detection

### Stage 2

Only when confidence is low, use a small local classifier/model.

Possible implementation:

```text
TF-IDF
+
Logistic Regression
```

or a small local embedding-based classifier.

The classifier can output:

```text
SQL:       0.85
RAG:       0.05
Analytics: 0.07
Hybrid:    0.03
```

Then use the highest-confidence route if it exceeds a threshold.

Example:

```text
confidence >= 0.80
    ↓
execute route

confidence < 0.80
    ↓
Hybrid / fallback analysis
```

The exact threshold will be determined through evaluation rather than arbitrarily fixed.

---

# 15. Router Design Principle

The router should be:

```text
Fast
Deterministic where possible
Explainable
Low-cost
Testable
Expandable
```

We should be able to log:

```text
query
detected_intent
detected_entities
selected_route
confidence
fallback_reason
```

Example:

```text
Query:
"Which IPOs had high QIB subscription but poor listing gains?"

Intent:
comparison + analytical

Entities:
QIB subscription
listing gain

Route:
ANALYTICS

Confidence:
0.94
```

This makes the router measurable and debuggable.

---

# 16. Important LLM Rule

The LLM should NOT be responsible for calculations that can be performed deterministically.

Wrong:

```text
LLM → calculate average listing gain
```

Correct:

```text
SQL/Python → calculate average
                  ↓
                LLM
                  ↓
          explain the result
```

The LLM handles:

- Reasoning
- Explanation
- Summarization
- Natural-language responses
- Combining retrieved evidence

SQL/Python handles:

- Calculations
- Aggregations
- Statistics
- Filtering
- Numerical comparisons

---

# 17. Analytics Layer

Initially support:

## IPO Performance

- Average listing gain
- Median listing gain
- Distribution of listing gains
- Sector-wise performance
- Year-wise performance

## Subscription

- QIB vs listing performance
- NII vs listing performance
- Retail vs listing performance
- Total subscription vs listing performance

## Financial Analysis

- Revenue growth vs performance
- Profit growth vs performance
- ROE vs performance
- Debt/Equity vs performance

## Valuation

- P/E vs listing gain
- P/E vs long-term performance
- Sector valuation comparison

## Issue Structure

- Fresh issue vs performance
- Issue size vs performance
- OFS percentage vs performance

---

# 18. Future Machine Learning Layer

After the analytical system is stable, a predictive ML layer may be added.

Potential objective:

```text
Predict probability of positive listing performance
```

Potential features:

```text
QIB subscription
NII subscription
Retail subscription
Issue size
Fresh issue %
OFS %
Revenue growth
Profit growth
ROE
ROCE
Debt/Equity
P/E
Sector
Market conditions
```

Potential models:

- Logistic Regression
- Random Forest
- Gradient Boosting

ML should be added only after sufficient historical data has been collected.

---

# 19. Initial Dataset Size

## Phase 1

20–30 IPOs

Purpose:

- Validate ingestion
- Validate schema
- Build initial RAG
- Test queries

## Phase 2

100–200 IPOs

Purpose:

- Historical analysis
- Sector analysis
- Subscription analysis
- Statistical relationships

## Phase 3

500+ IPOs

Purpose:

- Stronger statistical analysis
- ML experimentation
- More meaningful historical patterns

Do not attempt to collect every IPO before validating the pipeline.

---

# 20. Project Directory Structure

```text
ipo-rag/
│
├── data/
│   ├── raw/
│   │   ├── ipo/
│   │   └── documents/
│   │
│   ├── processed/
│   │   ├── ipo_data.parquet
│   │   ├── subscription.parquet
│   │   └── financials.parquet
│   │
│   └── embeddings/
│
├── src/
│   ├── ingestion/
│   │   ├── ipo_ingestion.py
│   │   └── document_ingestion.py
│   │
│   ├── preprocessing/
│   │   ├── clean_data.py
│   │   └── validate_data.py
│   │
│   ├── extraction/
│   │   └── pdf_extractor.py
│   │
│   ├── chunking/
│   │   └── chunk_documents.py
│   │
│   ├── embeddings/
│   │   └── generate_embeddings.py
│   │
│   ├── retrieval/
│   │   ├── faiss_index.py
│   │   └── retriever.py
│   │
│   ├── analytics/
│   │   ├── ipo_analysis.py
│   │   └── statistics.py
│   │
│   ├── routing/
│   │   ├── query_router.py
│   │   ├── intent_detector.py
│   │   └── entity_extractor.py
│   │
│   └── llm/
│       └── ollama_client.py
│
├── sql/
│   ├── schema.sql
│   └── queries.sql
│
├── evaluation/
│   ├── questions.json
│   └── evaluate.py
│
├── app/
│   ├── api.py
│   └── ui.py
│
├── notebooks/
│
├── tests/
│
├── docker-compose.yml
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

---

# 21. Development Process

## Phase 1 — Architecture & Database

Tasks:

- Finalize database schema
- Create PostgreSQL database
- Create IPO tables
- Define relationships
- Define data validation rules

Deliverable:

```text
Working PostgreSQL IPO database
```

---

## Phase 2 — Data Ingestion

Tasks:

- Identify official sources
- Build ingestion scripts
- Download IPO data
- Store raw data
- Normalize data
- Handle missing values
- Validate schemas
- Remove duplicates

Deliverable:

```text
Reliable structured IPO dataset
```

---

## Phase 3 — IPO Analytics

Tasks:

- Build analytical functions
- Calculate listing gains
- Analyze subscriptions
- Analyze sectors
- Analyze valuations
- Analyze financial metrics
- Generate derived features

Deliverable:

```text
IPO Analytics Engine
```

---

## Phase 4 — Document Pipeline

Tasks:

- Download IPO documents
- Extract PDF text
- Clean extracted text
- Identify sections
- Create chunks
- Add metadata

Deliverable:

```text
Structured IPO document corpus
```

---

## Phase 5 — Embeddings & FAISS

Tasks:

- Select local embedding model
- Generate embeddings
- Build FAISS index
- Create metadata mapping
- Implement similarity search
- Test Top-K retrieval

Deliverable:

```text
Working local vector retrieval system
```

---

## Phase 6 — RAG

Tasks:

- Build retrieval pipeline
- Retrieve relevant chunks
- Construct context
- Connect Ollama
- Generate grounded responses
- Add source/page references

Deliverable:

```text
Working local RAG system
```

---

## Phase 7 — Query Router

Tasks:

- Query normalization
- Entity extraction
- SQL routing
- RAG routing
- Analytics routing
- Hybrid routing
- Confidence scoring
- Fallback handling

Deliverable:

```text
Unified IPO question-answering system
```

---

## Phase 8 — API & UI

Tasks:

- Build FastAPI backend
- Build Streamlit interface
- Connect backend to RAG/analytics
- Display answers
- Display calculations
- Display sources

Deliverable:

```text
Usable IPO Research Application
```

---

## Phase 9 — Evaluation

Create a benchmark dataset of approximately 50 questions.

Example:

```text
15 SQL questions
15 RAG questions
10 Analytics questions
10 Hybrid questions
```

Evaluate:

- Router accuracy
- Retrieval accuracy
- Answer correctness
- Citation accuracy
- Groundedness
- Hallucination
- Latency
- Failure rate

---

## Phase 10 — Engineering & Hardening

Add:

- Unit tests
- Integration tests
- Logging
- Error handling
- Caching
- Document versioning
- Data validation
- Idempotent ingestion
- Query tracing
- Configuration management

---

# 22. Data Engineering Requirements

## Idempotent ingestion

Running the pipeline twice should not create duplicates.

Use:

```text
ipo_id
document_hash
chunk_hash
source_url
document_version
```

to identify already-processed data.

## Version-aware documents

Preserve:

```text
DRHP v1
DRHP v2
RHP
Prospectus
```

rather than blindly overwriting documents.

## Reproducibility

Store:

```text
source_url
download_timestamp
document_hash
document_version
```

---

# 23. Observability

Use structured logging.

Important fields:

```text
request_id
query
query_type
detected_entities
selected_route
route_confidence
retrieved_chunks
retrieval_scores
latency
LLM_model
sources
errors
```

---

# 24. Error Handling

Gracefully handle:

- Invalid IPO name
- Missing data
- Missing documents
- Failed PDF extraction
- Empty retrieval results
- Database errors
- FAISS errors
- LLM unavailable
- Invalid SQL generation
- Source unavailable
- Malformed documents

Do not invent answers when evidence is unavailable.

Example:

> I could not find sufficient evidence in the available IPO data/documents to answer this confidently.

---

# 25. RAG Quality Principles

## Groundedness

Answers should be based on retrieved evidence.

## Citation

Relevant answers should include:

```text
Document
Section
Page
Source
```

## Retrieval Quality

Measure:

```text
Recall@K
Precision@K
MRR
NDCG
```

## Answer Quality

Measure:

```text
Correctness
Groundedness
Citation accuracy
Hallucination rate
```

---

# 26. Security & Configuration

Use:

```text
.env
```

for local configuration.

Never commit:

```text
credentials
API keys
private data
.env
```

to GitHub.

Use `.gitignore`.

---

# 27. Docker Strategy

The project should eventually run using Docker Compose.

```text
Docker Compose
│
├── PostgreSQL
├── FastAPI
└── Streamlit
```

Ollama can initially run directly on the host machine.

---

# 28. Future Cloud Architecture

Cloud deployment is NOT part of the initial implementation.

Possible future mapping:

```text
LOCAL                    AWS

Local Files       →      S3
PostgreSQL        →      RDS
Docker            →      ECS/Fargate
Python Scheduler  →      EventBridge
Python Workers    →      ECS/Lambda
Local Logs        →      CloudWatch
.env              →      Secrets Manager
Local LLM         →      Hosted LLM/API
```

The application should use clean interfaces so infrastructure can be replaced later.

---

# 29. What NOT to Build Initially

Do not initially focus on:

- Kubernetes
- Microservices
- AI agents
- Fine-tuning LLMs
- Paid APIs
- Cloud deployment
- Hosted vector databases
- Complex LangChain pipelines
- Real-time trading
- Autonomous browsing agents
- Complex frontend

---

# 30. Development Philosophy

Follow:

```text
Simple
   ↓
Correct
   ↓
Measurable
   ↓
Robust
   ↓
Scalable
```

Do not add a technology simply because it is popular.

Every component should solve a specific problem.

---

# 31. Expected Final User Flow

Example question:

> Which Indian IPOs had high QIB subscription but poor listing gains?

System:

```text
User Question
      ↓
Query Router
      ↓
SQL / Analytics
      ↓
Retrieve IPO data
      ↓
Calculate relationship
      ↓
Identify relevant IPOs
      ↓
Optional RAG lookup
      ↓
Retrieve company/document context
      ↓
Local LLM
      ↓
Generate explanation
      ↓
Display:
    - Result
    - Analysis
    - Supporting data
    - Sources
```

---

# 32. Final Project Vision

## AI-Powered Indian IPO Research Assistant

The final application should combine:

```text
             ┌──────────────────┐
             │ IPO Data          │
             └────────┬─────────┘
                      │
             ┌────────▼─────────┐
             │ Data Engineering │
             └────────┬─────────┘
                      │
          ┌───────────┴───────────┐
          │                       │
          ▼                       ▼
   Structured Data           IPO Documents
          │                       │
          ▼                       ▼
     PostgreSQL                FAISS
          │                       │
          └───────────┬───────────┘
                      ▼
                  Analytics
                      │
                      ▼
                 Query Router
                      │
                      ▼
                 Local LLM
                      │
                      ▼
              Research Answer
                      │
                      ▼
             Evidence + Sources
```

The objective is not simply to create a chatbot.

The objective is to build a reliable research system that can:

- Understand IPO data
- Analyze historical IPO patterns
- Retrieve information from IPO documents
- Perform statistical analysis
- Answer natural-language questions
- Combine structured and unstructured information
- Explain analytical results
- Provide supporting evidence
- Run entirely locally
- Be scalable to cloud infrastructure later

---

# 33. Initial Project Milestones

### Milestone 1

```text
PostgreSQL database
+
IPO schema
+
20–30 IPOs
```

### Milestone 2

```text
IPO analytics
+
historical patterns
```

### Milestone 3

```text
IPO PDFs
+
PyMuPDF
+
chunking
```

### Milestone 4

```text
Embeddings
+
FAISS
+
retrieval
```

### Milestone 5

```text
Ollama
+
RAG
```

### Milestone 6

```text
SQL
+
RAG
+
Analytics
+
Query Router
```

### Milestone 7

```text
FastAPI
+
Streamlit
```

### Milestone 8

```text
Evaluation
+
Testing
+
Logging
+
Docker
+
Documentation
```

---

# 34. Estimated Timeline

Assuming approximately 1–2 hours of focused work per day:

### MVP

Approximately 4 weeks.

### Portfolio-quality version

Approximately 6–8 weeks.

The duration depends mainly on:

- Data collection complexity
- Number of IPOs
- PDF quality
- Local hardware
- RAG tuning
- Evaluation/testing

Prioritize correctness and reliability over speed.

---

# 35. Current Development Status

```text
[ ] Architecture finalized
[ ] Database schema
[ ] PostgreSQL setup
[ ] IPO data ingestion
[ ] Data cleaning
[ ] IPO analytics
[ ] PDF ingestion
[ ] PDF extraction
[ ] Chunking
[ ] Embeddings
[ ] FAISS
[ ] RAG
[ ] Ollama
[ ] Query Router
[ ] FastAPI
[ ] Streamlit
[ ] Evaluation
[ ] Testing
[ ] Logging
[ ] Docker
[ ] Documentation
```

---

# 36. Immediate Next Step — Phase 1

The first implementation task is:

## Design the PostgreSQL database schema

We will define:

1. Tables
2. Columns
3. Data types
4. Primary keys
5. Foreign keys
6. Relationships
7. Constraints
8. Indexes
9. Source for each field
10. Derived/calculated fields

Then implement:

```text
Database
    ↓
Data ingestion
    ↓
Data validation
    ↓
Analytics
    ↓
Documents
    ↓
FAISS
    ↓
RAG
    ↓
Query Router
    ↓
Application
```

This order should be maintained unless there is a strong technical reason to change it.
