# Technical Specification: FastRender Swarm & MCP

## 1. Swarm Architecture
We implement the **FastRender Pattern**:
- **Planner:** Uses Gemini 3 Pro to decompose SRS goals into a Task DAG.
- **Worker:** Ephemeral processes that execute MCP Tool calls.
- **Judge:** Validates output against `SOUL.md` constraints using Optimistic Concurrency Control (OCC).

## 2. API & Data Contracts
### Trend Object (JSON)
{
  "trend_id": "uuid",
  "source_resource": "mcp://news/latest",
  "relevance_score": "float (0.0 - 1.0)",
  "status": "PENDING | APPROVED | REJECTED"
}

## 3. Database Schema (PostgreSQL)
- **Table: Agents** (id, soul_config, wallet_address)
- **Table: Memory_Semantic** (vector_id, agent_id, embedding, content)