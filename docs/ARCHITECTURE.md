# Data Pipeline Architecture

```mermaid
flowchart TD
 A[Editorial request intake] --> B[Contract validation]
 B --> C[Catalog and playlist context]
 C --> D[Intake specialist]
 C --> E[Research specialist]
 C --> F[Curation analysis specialist]
 C --> G[Risk and policy specialist]
 D --> H[Orchestrator]
 E --> H
 F --> H
 G --> H
 H --> I{Risk and score router}
 I --> J[Tier 1: prepared recommendation plus random audit]
 I --> K[Tier 2: OPEN editorial review]
 I --> L[Tier 3: specialist escalation]
 J --> M[Decision ledger]
 K --> M
 L --> M
 M --> N[BigQuery analytics]
 N --> O[Looker Studio]
 M --> P[Governed feedback and offline evaluation]
```

## Data flow
Synthetic CSV source tables -> Python/pandas pipeline -> decision ledger and review queue -> BigQuery -> SQL views -> Looker Studio.

## Decision contract
Store request identifiers, tier, routing reason, recommendation score, risk score, flags, JSON evidence, review state, and ruleset/prompt versions.

## Security
No personal data, listening histories, audio, lyrics, or proprietary catalog data. Never commit secrets. Future LLM integration must send minimum necessary data and store credentials outside GitHub (environment variables or Secret Manager).

## Agent design
Specialists are deterministic, separately testable modules. An optional Gemini evidence-summary adapter is implemented. It is not used for scoring or routing and may not override hard-stop policy or make final editorial publication decisions. Claude/OpenAI adapters remain future extensions.
