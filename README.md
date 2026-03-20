# Race Management System — AWS Cloud & AI Redesign

This project demonstrates a **cloud‑native, serverless redesign** of a race management system with an **AI‑powered query assistant** using Retrieval‑Augmented Generation (RAG). It includes:

- Structured race data (participants, races, results)
- Event‑driven architecture with AWS Lambda + API Gateway
- AI layer for natural language queries using RAG + LLM
- Monitoring and analytics capabilities

---

## 🧠 Features

✅ Serverless architecture (AWS Lambda + API Gateway + DynamoDB)  
✅ Structured JSON data for races, participants, results  
✅ AI querying using RAG (structured context → LLM responses)  
✅ Supports:
- “Who won Series 1?”
- “What was the best finish time in Pair Race?”
- “List podium finishers for Race X”
- etc.

---

## 🚀 Architecture (Overview)

![AWS Architecture Diagram](docs/aws-architecture.png)

This architecture is designed for scalability and reliability:

- **API Gateway** – entry point for client requests  
- **Lambda (API)** – orchestrates data retrieval & RAG context
- **DynamoDB** – operational structured store for race data  
- **SQS / EventBridge** – event processing (batch jobs / scoring)
- **AI Layer (LLM)** – natural language answers based on structured context
- **S3** – reports & assets  
- **CloudWatch** – logs, metrics, alarms

---

## 📁 Dataset Structure

Files in `/data`:

| File | Description |
|------|-------------|
| `participants.json` | Participant details |
| `races.json` | Race definitions |
| `results.json` | Race results |
| `series.json` | Series metadata (overall winners) |

These JSON files are ingested by Lambda or local Python scripts for demos.

---

## 🛠 Running Locally (Demo)

1. Install dependencies:
```bash
pip install openai