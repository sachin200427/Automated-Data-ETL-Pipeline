# Automated Data ETL Pipeline & Relational Warehousing

A production-grade, modular *Extract, Transform, Load (ETL)* data engineering pipeline designed to ingest real-time nested data from external REST APIs, apply structural transformations, and load verified schemas into a relational SQL storage engine.

## 🛠️ Tech Stack & Engineering Toolkit
* *Language:* Python 3.12+
* *Data Manipulation:* Pandas, In-built Collections
* *Database Engine:* SQLite / Relational Storage
* *Network Layer:* Requests (HTTP Client)

---

## 🏗️ Pipeline Architecture

### 1. Ingestion Layer (Extract)
* Connects to transactional endpoints using python requests abstraction layers.
* Performs network error handling with structural try-except blocks to maintain target pipeline uptime.
* Ingests raw multi-layered nested JSON structures into dynamic Pandas DataFrames.

### 2. Processing & Integrity Layer (Transform)
* *Schema Normalization:* Extracts high-density nested attributes from dynamic structures.
* *Data Type Enforcement:* Explicitly typecasts unique identifiers to proper integer constraints.
* *Text Cleansing:* Standardizes user metadata by performing case normalization (str.lower()) and stripping whitespace anomalies from email entities.
* *Audit Metadata:* Appends automated data-engineering audit columns (processed_at timestamp metrics) to track operational logging.
* *De-duplication:* Deduplicates pipeline batches ensuring structural integrity before database commits.

### 3. Warehousing Layer (Load)
* Instantiates transaction pooling to safe standalone SQL local engines (company_warehouse.db).
* Utilizes *Incremental Load Routines* (if_exists='append') ensuring safe operational persistence without compromising older partitions.
* Performs database verification queries post-transaction to assert final batch volumes.
*
