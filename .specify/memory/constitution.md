<!-- SYNC IMPACT REPORT
Version change: N/A → 1.0.0 (initial project constitution)
Added sections: All principles and sections for the new project
Removed sections: None (new constitution)
Modified principles: N/A (new project)
Templates requiring updates: ⚠ pending review of .specify/templates/plan-template.md, .specify/templates/spec-template.md, .specify/templates/tasks-template.md
Follow-up TODOs: None
-->

# Spec-Driven Book with Embedded RAG Chatbot Constitution

## Core Principles

### Spec-First Development
All features and functionality must be specified in detail before implementation begins. Claude Code implements only what is explicitly defined in the specs. All behavior must be traceable back to specifications.

### Technical Accuracy and Consistency
All content and code examples must be technically accurate, consistent, and verified. Code snippets must be runnable or clearly labeled as illustrative. All architectural decisions must be justified and documented.

### Retrieval-Grounded Answers Only
The RAG chatbot must provide answers strictly grounded in the book content or user-selected text. No hallucinations or fabricated information is allowed. Responses must be source-grounded with references to the original content.

### Reproducible Architecture
All architecture and infrastructure must be reproducible and documented. The Docusaurus book and RAG backend must be deployable using the specified technology stack with clear setup instructions.

### Security and Configuration Management
No hardcoded secrets or credentials. All sensitive configuration must be managed through environment variables or secure configuration management. APIs must be properly documented.

### MDX Documentation Standard
All book content must follow MDX standards for Docusaurus. Content must be structured appropriately with clear navigation, runnable examples, and progressive difficulty across chapters.

## Technology Stack Requirements

Frontend: Docusaurus with GitHub Pages deployment. Backend: FastAPI for RAG services. Database: Neon Serverless Postgres. Vector Storage: Qdrant Cloud (Free Tier). AI Integration: OpenAI Agents / ChatKit SDKs. Deployment constrained to free-tier cloud usage.

## Development Workflow

Spec-Kit Plus defines the source of truth for all development. Claude Code implements only what specs define. All changes must be traceable. Implementation must match specifications exactly. Regular compliance reviews required.

## Governance

This Constitution supersedes all other development practices. Amendments require explicit documentation and approval. All pull requests and reviews must verify constitutional compliance. Complexity must be justified with clear benefits. The constitution governs all project decisions and trade-offs.

**Version**: 1.0.0 | **Ratified**: 2025-12-20 | **Last Amended**: 2025-12-20
