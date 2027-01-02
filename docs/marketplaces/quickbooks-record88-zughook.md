# QuickBooks Online Integration Guide — Record88 & ZugHook

Connect **QuickBooks Online** with **[record88.dev](https://record88.dev)** (bank/treasury statement & NACHA ACH automation) and **[zughook.dev](https://zughook.dev)** (EU e-invoice rendering & KoSIT validation).

## 1. EU E-Invoicing (`zughook.dev`)
Turn finalized QuickBooks Online invoices into KoSIT-compliant **ZUGFeRD 2.5.2 PDF/A-3b**, **XRechnung 3.0.2**, **Factur-X**, or **Peppol BIS Belgium** files:

- **Webhook intake:** Configure a tenant endpoint in `https://zughook.dev/app` and point QuickBooks Online webhooks (or your Zapier/Make/n8n scenario) to:
  ```
  POST https://api.zughook.dev/v1/hooks/quickbooks/{endpoint_id}
  ```
- **Direct API conversion:**
  ```
  POST https://api.zughook.dev/v1/render?provider=quickbooks&profile=zugferd-2.5
  Authorization: Bearer <ZUGHOOK_API_KEY>
  ```
- **DATEV handoff:** Export SKR03/SKR04 EXTF v700 CSV via `POST https://api.zughook.dev/v1/export/datev`.

## 2. Treasury & Bank Reconciliation (`record88.dev`)
Automate BAI2, MT940, ISO 20022 `camt.052`/`camt.053`/`camt.054`, and NACHA ACH files alongside QuickBooks Online:

- **Parse & normalize bank feeds:** `POST https://record88.dev/v1/parse`
- **Audit / lint before upload:** `POST https://record88.dev/v1/lint`
- **Compile outbound NACHA ACH / Positive Pay / `pain.001`:** `POST https://record88.dev/v1/compile`
- **Reconcile returns (`pain.002` / ACH R-codes):** `POST https://record88.dev/v1/reconcile/returns`

## Pre-Built Automation
- **n8n nodes:** `n8n-nodes-record88`, `n8n-nodes-zughook`
- **Zapier & Make connectors:** See `connectors/zapier/` and `connectors/make/` in this repository.

## Legal & Support
- ZugHook Privacy / Terms: https://zughook.dev/privacy · https://zughook.dev/terms
- Record88 Privacy / Terms: https://record88.dev/privacy · https://record88.dev/terms
- Support: `support@isomerica.net` · Operated by [isomerica labs](https://isomerica.net).
