# ⚡ Sadat Energy & Versorgung GmbH — AI Utility Triage System
### KI-gestützte Kunden- und Zählerstand-Triage (n8n + Groq LLM)

🌐 **Live Demo UI:** [https://www.sadatmahmud.com/utility-ai-triage/](https://www.sadatmahmud.com/utility-ai-triage/)

---

## 🇩🇪 Projektübersicht (Deutsch)

Ein KI-gestützter Triage-Prototyp für Energieversorger und Stadtwerke. Eingehende Kundenmeldungen und Zählerstände (Strom, Gas, Wasser) werden in Echtzeit gegen historische Verbrauchs-Baselines geprüft, automatisch klassifiziert und mit einem fertigen deutschen Antwortentwurf versehen.

### Routing-Logik (3 Triage-Lanes)
| Lane | Bedeutung | Auslöser / Regeln |
| :--- | :--- | :--- |
| **`EMERGENCY`** | Sofortiger Notdienst (112 / Bereitschaft) | Gasgeruch, Feuer, Funken, Wasserrohrbruch, kompletter Versorgungsausfall |
| **`HUMAN_REVIEW`** | Manuelle Sachbearbeitung | Ungewöhnlicher Verbrauchssprung (`> 3x` Monatsdurchschnitt), negativer Verbrauch, unbekannte Zählernummer |
| **`AUTO_LOG`** | Automatische Verbuchung | Plausibler Zählerstand innerhalb der historischen Baseline |

---

## 🇬🇧 Project Overview (English)

An AI-powered customer message and meter-reading triage prototype built for German utility providers (*Stadtwerke / Energieversorger*). Incoming submissions across **Strom** (Electricity), **Gas**, and **Wasser** (Water) are evaluated in under ~1.5 seconds against known meter baselines using **n8n** and **Groq**, returning structured routing decisions and polite German customer replies.

### System Architecture
```text
[Frontend UI / Webhook Client]
              │  POST /webhook/utility-triage (JSON)
              ▼
        [n8n Webhook]
              │
              ▼
  [HTTP Request → Groq API]   ──► Baseline-aware classification (JSON mode)
              │
              ▼
   [JavaScript Code Node]     ──► Ticket ID generation, schema normalization
              │
              ▼
    [Respond to Webhook]      ──► Structured JSON + German draft reply
```

### Example API Response (`EMERGENCY`)
```json
{
  "ticket_id": "TCK-528629",
  "timestamp": "2026-12-15T18:25:31.413Z",
  "company": "Sadat Energy & Versorgung GmbH",
  "customer_id": "CUST-309",
  "meter_number": "2GAS8839201144",
  "utility_type": "Gas",
  "reported_value": 4835,
  "anomaly_flag": true,
  "route_lane": "EMERGENCY",
  "reason": "Gasgeruch im Keller, mögliche Gasleckage",
  "draft_response_de": "Sehr geehrte Kundin, sehr geehrter Kunde, wir haben Ihre Meldung erhalten..."
}
```

### Repository Structure
* `frontend/index.html` — Interactive German triage dashboard with one-click presets (`AUTO_LOG`, `HUMAN_REVIEW`, `EMERGENCY`)
* `python-tests/` — Automated end-to-end verification suite testing all three triage lanes

### Quick Start (Local Testing)
1. Open your **n8n** instance (hosted live on **n8n Cloud** at `https://sadat-triage.app.n8n.cloud` or locally on `http://localhost:5678`) and ensure the `utility-triage` workflow is published.
2. Open the [Live Demo UI](https://www.sadatmahmud.com/utility-ai-triage/) (or open `frontend/index.html` locally) and click any preset button to test live AI routing.
3. Run the automated Python verification suite:
   ```bash
   python3 python-tests/test_all_ 