# Core Agency Operational SOPs & Seven-Part Template

## Standardized Seven-Part Agency SOP Template (Reviewed Quarterly)

Every recurring agency workflow must be codified with all seven fields:
1. **Title & Version Date** (explicit ISO date; avoid relative time words that go stale silently)
2. **Single-Sentence Purpose**
3. **Trigger Scope** (exact event, webhook, or calendar cadence)
4. **Required Tools / MCP Servers** (explicit read vs. write scopes)
5. **Numbered Execution Steps**
6. **Edge Cases & Fallback Routing** (including offline-buying partner handoff where applicable)
7. **Binary QA Checklist** (deterministic pass/fail checks before completion)

## Four Mandatory Account Operational Gates

### 1. Zero-Founder Onboarding & Offboarding
- **Onboarding (triggered automatically on signed contract + deposit):**
  - Provision structured client cloud storage (`01_Strategy`, `02_Brand_Tokens`, `03_Creative_WIP`, `04_Approved_for_Publish`, `05_Ledgers_Analytics`, `06_Legal_Provenance`).
  - Initialize PM workspace, CoALA Semantic/Episodic namespaces, and Agent Data Handling Policy (ADHP).
  - Run mandatory IAB TCF v2.3 CMP and sGTM/CAPI audit before connecting live ad accounts.
  - Request partner-level Business Manager / Google MCC / LinkedIn / TikTok / Klaviyo roles using time-limited SSO (never shared personal credentials).
  - Place all write-capable ad/CRM integrations into **1-to-2-week read-only shadow burn-in**.
- **Offboarding (triggered immediately at contract end):**
  - Revoke all SSO, OAuth tokens, and partner seats on Day 0 of termination.
  - Export Semantic/Episodic deliverables, C2PA provenance ledger, and billing reconciliations to the client handoff archive.

### 2. Dual-Verified Campaign Pre-Flight
- Enforce campaign naming taxonomy: `[ClientCode]-[Objective]-[MMYY]` (e.g., `ACME-PROSPECTING-1226`, `ACME-RETARGET-1226`).
- Require **second-person human verification** on daily/lifetime budgets, start/end dates, geo targeting, and billing account binding.
- Validate UTM parameters (`utm_source`, `utm_medium`, `utm_campaign`, `utm_content`) across every destination URL.
- Verify live landing-page HTTP `200`, Google Consent Mode v2 + TCF v2.3 pre-consent tag blocking, and server-side pixel/CAPI firing before activation.

### 3. 48-Hour Consolidated Creative Approvals
- Package all brief-checked, Anti-Slop-validated (`>=90/100`), and legal-screened assets into **one review link**.
- Consolidate all client comments into **one numbered revision ticket** (preventing fragmented Slack/email edits).
- Log the mandatory versioned human creative edit pass (for USCO copyright protection) and move signed-off files strictly into `Approved_for_Publish`.

### 4. Source-Verified Reporting
- Cross-check every reported revenue, order, lead, and spend KPI directly against raw client billing/ERP/commerce ledgers and platform spend invoices—never rely solely on self-attributed platform ROAS.
- Pair every reporting cycle with **exactly three concrete, owner-assigned actionable insights** tied to marginal contribution margin (`CM3`) or incremental lift.
