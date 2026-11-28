# Conversation command contracts
These are agent requests, not installed Hermes slash commands.

| Request | Output |
|---|---|
| /conduct status | Overview and open questions |
| /gate check | Evidence-based G1 checklist |
| /log decision | Explicit human decision, source/date |
| /research start or market | Market and source register |
| /research competitors, brand, pricing, reviews | Respective evidence-backed profiles |
| /collect competitor [name] | Permitted captures, inventory, hashes |
| /collect status | Coverage and gaps |
| /audit waves | Launch baseline and factual intake |
| /audit competitors | Identical criteria for priority rivals |

Local executable checks: python scripts/waves.py status, check, gate. Research requires an actual agent session; these commands do not launch one.
