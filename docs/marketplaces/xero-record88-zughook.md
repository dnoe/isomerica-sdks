# Xero Integration Guide — Record88 & ZugHook

Connect **Xero** with **[record88.dev](https://record88.dev)** (bank statement & ISO 20022 / BAI2 / MT940 reconciliation) and **[zughook.dev](https://zughook.dev)** (EU e-invoicing with KoSIT validation).

## 1. EU E-Invoicing (`zughook.dev`)
Generate KoSIT-verified **ZUGFeRD 2.5.2 PDF/A-3b**, **XRechnung 3.0.2**, **Factur-X 1.09**, and **Peppol BIS Belgium** documents from Xero invoices:

- **Webhook intake:** Configure a Xero webhook endpoint in `https://zughook.dev/app` and send signed Xero events to:
  ```
  POST https://api.zughook.dev/v1/hooks/xero/{endpoint_id}
  ```
- **Direct API conversion:**
  ```
  POST https://api.zughook.dev/v1/render?provider=xero&profile=xrechnung-3.0
  Authorization: Bearer <ZUGHOOK_API_KEY>
  ```
- **Mandatory buyer fields:** Attach `Leitweg-ID` (DE), `SIRET`/`SIREN` (FR), or `KBO/BCE` (BE) in reference/metadata fields before rendering.

## 2. Bank Reconciliation & Outbound Payments (`record88.dev`)
Parse and reconcile enterprise bank files into structured JSON ready for Xero Journals, Bank Transactions, or Batch Payments:

- **Parse statements (BAI2, MT940, camt.053, NACHA):** `POST https://record88.dev/v1/parse`
- **Structural & checksum lint:** `POST https://record88.dev/v1/lint`
- **Compile outbound `pain.001` / Positive Pay / ACH:** `POST https://record88.dev/v1/compile`
- **Reconcile payment returns:** `POST https://record88.dev/v1/reconcile/returns`

## Pre-Built Automation
- **n8n nodes:** `n8n-nodes-record88`, `n8n-nodes-zughook`
- **Zapier & Make connectors:** See `connectors/zapier/` and `connectors/make/` in this repository.

## Legal & Support
- ZugHook Privacy / Terms: https://zughook.dev/privacy · https://zughook.dev/terms
- Record88 Privacy / Terms: https://record88.dev/privacy · https://record88.dev/terms
- Support: `support@isomerica.net` · Operated by [isomerica labs](https://isomerica.net).
