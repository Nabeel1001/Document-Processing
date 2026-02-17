#  AI-Powered Claim Processing Pipeline  
### FastAPI + LangGraph + Multi-Agent System

An intelligent insurance claim processing system that analyzes medical claim PDFs,
segregates documents using AI, extracts structured data using multiple agents,
and exposes the functionality via a REST API.

---

##  Overview

This project implements a multi-agent document processing pipeline using LangGraph
and FastAPI. It processes unstructured medical claim PDFs and converts them into
structured JSON data for downstream insurance workflows.

The system uses an AI-powered segregator to classify document pages and routes
relevant pages to specialized extraction agents.

---

##  Key Features

- AI-powered document segregation
- LangGraph-based multi-agent orchestration
- Parallel extraction agents
- Structured JSON output
- REST API with FastAPI
- Swagger UI for testing
- Local and API-based execution
- Secure environment variable handling

---

##  System Architecture

START
↓
Segregator Agent (LLM)
↓
┌──────────────┬───────────────┬───────────────┐
│ │ │ │
ID Agent Discharge Agent Bill Agent
│ │ │
└──────────────┴───────────────┴───────────────┐
↓
Aggregator
↓
END

## Technology Stack

- Python 3.10+
- FastAPI
- LangGraph
- LangChain
- OpenAI GPT
- PyPDF
- Uvicorn