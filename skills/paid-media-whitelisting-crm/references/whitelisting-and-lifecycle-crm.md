# Creator Whitelisting Governance & Lifecycle CRM (Email & SMS)

## Creator Whitelisting Protocol (Meta Partnership Ads & TikTok Spark Ads)
- **Access Architecture:**
  - *Meta Partnership Ads:* Account-level or content-level Business Manager permissions enabling dark-post testing (NEVER share creator passwords/logins).
  - *TikTok Spark Ads:* Post authorization codes. **CRITICAL 2026 CHANGE:** Default Spark Ads authorization codes shortened to **60 days** in April 2026. Lapsed Spark codes or removed Meta Partnership tags cause live ads to **silently revert to standard brand-handle delivery without loud Ads Manager alerts**.
- **Usage Licensing Bands (Separate from Production/Base Fee):**
  - Nano / Micro: `$150–$500/month`
  - Mid-Tier: `$500–$1,500/month`
  - Macro: `20%–50%` of base sponsorship fee
- **Whitelisting Expiration Monitor & Four Mandatory MSA Clauses:**
  1. *Paid Ad Usage Rights* (explicit platforms, territories, duration)
  2. *Dark-Posting Rights* (allowing unpublished ad variations from creator handle)
  3. *24-to-48h Code Re-Authorization SLA* (preventing silent reversion; trigger renewal alerts at `<= 14 days` remaining)
  4. *Comment Moderation Rights* (and confirm live ads are paused immediately at contract end)

## Lifecycle Email Deliverability & RFM Margin Architecture
- **Authentication Stack:** Dedicated branded sending subdomain (`send.brand.com`) with aligned **SPF, DKIM, and DMARC** progressing strictly `p=none; rua=mailto:...` -> `p=quarantine` -> `p=reject` across Gmail, Yahoo, Microsoft Outlook.com (`>5,000/day` bulk senders), and Apple iCloud (plus **ARC headers**).
- **List Hygiene & Segmentation:** Typo validation at form capture -> branch new signups on 30-day engagement -> confine regular campaigns strictly to **90-to-180-day Engaged Segments** -> route `180d+` unengaged profiles into an automated **Sunset Flow**.
- **Klaviyo Deliverability Health Targets:**
  - Bounce Rate **`< 1.0%`**
  - Unsubscribe Rate **`< 0.3%`**
  - Spam Complaint Rate **`< 0.01%`**
  - Open Rate **`> 33%`** | Click Rate **`> 1.2%`**
- **Nightly Percentile RFM Margin Playbook:**
  - *Champions:* Early product-drop access & VIP perks—**NEVER unnecessary discounts** (cuts Champion promo cost `22%` and lifts referrals `14%`).
  - *Recent / Potential Loyalists:* 30-day second-order conversion flows triggered by category & 3x-browse signals.
  - *At Risk:* Targeted win-back incentives reserved strictly for slipping buyers.

## Behavioral SMS Automation & Strict Statutory Quiet Hours
- **Performance Edge (Klaviyo 183k-brand benchmark):** Automated behavior-triggered SMS flows generate **`45.2%` of SMS revenue from just `7.6%` of message volume** (`9.65%` CTR vs. `5.60%` broadcasts; `1.90%` placed-order CVR [`7.0x` lift vs. `0.27%` broadcasts]; `64.4%` of flow revenue from first-time buyers).
- **Priority Behavioral Flows:** (1) Welcome + Contact Card, (2) Single Cart/Checkout Nudge (`1–2h` after Email 1), (3) Browse Abandonment, (4) Back-in-Stock / Price-Drop, (5) Post-Purchase.
- **Mandatory SMS Compliance Gates:**
  - Active **10DLC** brand/campaign registration.
  - Timestamped **1-to-1 TCPA written consent** retrievable in **`< 10 minutes`** for audit.
  - Instant `STOP` opt-out processing.
  - Frequency caps: **`<= 1` cart-abandonment SMS per 24 hours** and **`<= 1` promotional text per day**.
  - **Strict Local Quiet Hours:** Send promotional/cart SMS strictly inside **`12:00 PM to 8:00 PM` recipient local time** (simultaneously clearing federal TCPA and stricter state laws in **Florida, Texas, Oklahoma, Washington, Connecticut, and Maryland**).
