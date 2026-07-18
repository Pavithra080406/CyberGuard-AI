# CyberGuard AI - System Architecture

## Project Title

CyberGuard AI: An Intelligent Security Log Analysis and Threat Intelligence System Using Explainable AI and Retrieval-Augmented Generation (RAG)

---

## Objective

CyberGuard AI is an AI-powered cybersecurity platform that automatically analyzes security logs, detects suspicious activities, enriches alerts using threat intelligence, maps attacks to the MITRE ATT&CK framework, explains AI decisions using Explainable AI (SHAP), and allows analysts to investigate incidents through a Retrieval-Augmented Generation (RAG) chatbot.

---

## High-Level Architecture

User
    │
    ▼
React Frontend
    │
    ▼
FastAPI Backend
    │
    ├──────────────┐
    │              │
    ▼              ▼
MongoDB      AI Processing Engine
                    │
      ┌─────────────┼──────────────┐
      ▼             ▼              ▼
Hybrid Parser   XGBoost      SHAP Explainability
      │
      ▼
Threat Intelligence Module
      │
      ▼
MITRE ATT&CK Mapper
      │
      ▼
Vector Database (ChromaDB)
      │
      ▼
Gemini RAG Chatbot
      │
      ▼
Dashboard & PDF Report