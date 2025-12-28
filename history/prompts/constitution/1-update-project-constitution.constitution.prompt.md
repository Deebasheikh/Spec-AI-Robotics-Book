---
id: 1
title: "Update project constitution"
stage: constitution
date: "2025-12-20"
surface: "agent"
model: "Claude Sonnet 4.5"
feature: "none"
branch: "master"
user: "Administrator"
command: "/sp.constitution"
labels:
  - "constitution"
  - "spec-driven"
  - "rag-chatbot"
  - "documentation"
links:
  SPEC: "null"
  TICKET: "null"
  ADR: "null"
  PR: "null"
files:
  - ".specify/memory/constitution.md"
tests:
  - "none"
outcome: "completed"
evaluation: "successful"
---

# Update project constitution

## PROMPT_TEXT

```
Project: Spec-Driven Book with Embedded RAG Chatbot

Objective:
Write a technical book using Spec-Kit Plus and Claude Code, publish it with Docusaurus on GitHub Pages, and embed a RAG chatbot that answers only from book content or user-selected text.

Principles:
- Spec-first development
- Technical accuracy
- Retrieval-grounded answers only
- Reproducible architecture

Standards:
- MDX (Docusaurus)
- Runnable or labeled code
- Explicit specs for content, APIs, data, and RAG flow
- Claude Code implements specs only

RAG Stack:
- FastAPI
- OpenAI Agents / ChatKit
- Neon Serverless Postgres
- Qdrant Cloud (Free Tier)
- Book-wide + selected-text Q&A

Constraints:
- GitHub Pages deploy
- Free-tier usage
- No hardcoded secrets
- APIs documented

Success:
- Book deploys successfully
- RAG chatbot functions correctly
- Specs fully match implementation
```

## RESPONSE_TEXT

Successfully updated the project constitution at `.specify/memory/constitution.md` with the following changes:

- Set project name to "Spec-Driven Book with Embedded RAG Chatbot"
- Added 6 core principles: Spec-First Development, Technical Accuracy and Consistency, Retrieval-Grounded Answers Only, Reproducible Architecture, Security and Configuration Management, and MDX Documentation Standard
- Added Technology Stack Requirements section with Docusaurus, FastAPI, Neon Postgres, Qdrant Cloud, and OpenAI integration
- Added Development Workflow section aligned with Spec-Kit Plus methodology
- Set version to 1.0.0 with ratification date 2025-12-20
- Created Sync Impact Report documenting the changes