# Clio App Directory Integration Guide — Ledeshook (`ledeshook.dev`)

Integrate **[ledeshook.dev](https://ledeshook.dev)** with Clio Manage to validate, normalize, and convert legal e-billing exports (LEDES 1998B, LEDES 1998BI, LEDES XML 2.0/2.1, UTBMS codes) before submitting to corporate legal e-billing portals (Brightflag, Legal Tracker, TyMetrix 360, CounselLink).

## Prerequisites
- Active Clio Manage account
- Ledeshook API key (`https://ledeshook.dev/app`)

## Integration Architecture
1. **Export from Clio:** Export approved bills/invoices in LEDES 1998B, 1998BI, or CSV/JSON via Clio's Bill Export or API (`GET /api/v4/bills.json`).
2. **Validate & Normalize:** POST the payload to `POST https://api.ledeshook.dev/v1/validate` (or `/v1/convert`) with `Authorization: Bearer <LEDESHOOK_API_KEY>`.
3. **Catch Rejections Early:** Inspect structured findings for missing UTBMS task/expense/activity codes, bad invoice totals, mismatched tax rates, or duplicate line IDs before uploading to client billing portals.
4. **Proof-of-Receipt:** Optionally issue an `isomerica.receipt/v1` Ed25519 certificate (`POST /v1/receipts/issue`) for audit trails.

## Security & Data Handling
- **Zero-retention processing:** Billing payloads are validated in memory and never retained on disk or database.
- **Privacy & Legal:**
  - Privacy Policy: https://ledeshook.dev/privacy
  - Terms of Service: https://ledeshook.dev/terms
  - Refund Policy: https://ledeshook.dev/terms#refunds
  - Security Overview: https://ledeshook.dev/security
  - Support: `support@isomerica.net`

Operated by [isomerica labs](https://isomerica.net) · Pittsburgh, PA.
