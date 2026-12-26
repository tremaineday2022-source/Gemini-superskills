# AI, RAG & Agent Security Controls Reference

| Risk (OWASP LLM/Agentic) | Concrete Engineering Control |
| :--- | :--- |
| **Prompt Injection** | Data/instruction separation + deterministic code-layer policy checks + human approval gates on mutations |
| **Sensitive Info / PII Leakage** | Pre-retrieval ACL filtering in RAG + regex/DLP secret scrubbing on prompts, logs, and outputs |
| **Excessive Agency** | Scoped read-only tokens by default; separate read agent from guarded write tools; per-action rate/spend caps |
| **Insecure Output Handling** | Never `eval()` LLM strings; DOMPurify/HTML escaping; read-only DB role for Text-to-SQL |
| **Model Supply Chain** | Verify model repo hash/license; prefer `.safetensors` over `.pickle`/`.pt`; isolate inference containers |
