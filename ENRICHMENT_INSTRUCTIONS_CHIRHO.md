# For God so loved the world, that He gave His only begotten Son, that all who believe in Him should not perish but have everlasting life. — John 3:16

# Whitepages Enrichment Instructions

## Overview
This document describes how to enrich contacts in the "LJ 1 Chirho" Google Sheet with Whitepages data.

## Prerequisites
1. **SheetQL Server** must be running (Rust version):
   ```bash
   cd /Users/hallelujah/dev-aleluya/personal-aleluya/google-sheets-as-sql-chirho/rust-version-chirho && bunx wrangler dev
   ```
2. **Global CLI** available at: `sheetql-chirho` (symlinked from ~/bin-chirho/)
3. **MCP Tools**: domain-info-chirho MCP tool available for company location lookup

## Target Contacts
Prioritize contacts who are:
- **CEO, Owner, President, Founder** (decision-makers who can sell the company)
- Have a **website** (needed to find company location for Whitepages search)
- Do NOT already have `WP Confidence` filled in

## Enrichment Process

### Step 1: Find Next Contact to Enrich
```bash
sheetql-chirho --query-chirho "SELECT id_chirho, \"First Name\", \"Last Name\", \"Company Name\", \"Title\", \"Website\" FROM \"LJ 1 Chirho\" WHERE \"WP Confidence\" = '' LIMIT 30"
```

Look for rows where Title contains: Owner, CEO, President, Founder, Partner

### Step 2: Get Company Location
Use the domain info MCP tool or browse the company website to find:
- Company address (city, state)
- This helps narrow down Whitepages search

### Step 3: Search Whitepages
Navigate to: `https://www.whitepages.com/name/{First}-{Last}/{State}`

Example: `https://www.whitepages.com/name/Andrew-Meresse/OR`

### Step 4: Evaluate Results
Look for matches based on:
- **Location**: Person lives in or near company city/state
- **Age**: Reasonable age for business owner (typically 35-70)
- **Job title**: If shown, confirms employment
- **Previous addresses**: May have lived near company location
- **Related people**: May be related to other company contacts

### Step 5: Assign Confidence Level
- **high**: Job title confirmed, OR multiple location/address matches, OR related to known company person
- **medium**: In service area but no job confirmation
- **low**: No exact match found, or uncertain match

### Step 6: Update Google Sheet
```bash
sheetql-chirho --query-chirho "UPDATE \"LJ 1 Chirho\" SET \
  \"Mobile Whitepages\" = '{phones}', \
  \"WP Full Name\" = '{full_name}', \
  \"WP Address\" = '{address}', \
  \"WP Age\" = '{age}', \
  \"WP Phones\" = '{phones}', \
  \"WP Emails\" = '{emails}', \
  \"WP Confidence\" = '{high|medium|low}', \
  \"WP Notes\" = '{verification_notes}', \
  \"WP Enriched Date\" = '{YYYY-MM-DD}', \
  \"WP Other Candidates\" = '{count}' \
WHERE id_chirho = '{id}'"
```

## Column Definitions

| Column | Description |
|--------|-------------|
| `Mobile Whitepages` | Primary phone number(s) for outreach |
| `WP Full Name` | Full name as shown on Whitepages |
| `WP Address` | Current residential address |
| `WP Age` | Age or age range |
| `WP Phones` | All phone numbers found (comma-separated) |
| `WP Emails` | Email addresses found |
| `WP Confidence` | Match confidence: high, medium, or low |
| `WP Notes` | Verification notes explaining the match |
| `WP Enriched Date` | Date enrichment was performed |
| `WP Other Candidates` | Number of other people with same name found |

## Progress Tracking

Contacts enriched so far:
- [x] id=3: Kelli Evans (Quality Heating) - HIGH
- [x] id=4: James Hyland (Prime Plumbing) - MEDIUM
- [x] id=5: Rachel Egner (Steve's Plumbing) - HIGH
- [x] id=6: Deanna Marsh (Capps Plumbing) - LOW
- [x] id=7: Melvin Music (Keep Smiling) - HIGH
- [x] id=93: Andrew Meresse (A&E Plumbing, OR) - LOW (no match in OR)
- [x] id=90: Nicholas Spina (All Masters Plumbing, TX) - LOW (no match in TX)
- [x] id=122: Arnold Bowen (Bowen's Septic Tank, GA) - HIGH (phone matches company)

## Next Candidates (CEOs/Owners with websites)
From the query above, good next candidates include:
- id=49: Gordon Schroll - CEO - ABC Plumbing (FL)
- id=80: David Armbrust - President - Armbrust Plumbing (IL)
- id=101: Rick Baker - Co-Owner - Baker & Sons Plumbing
- id=58: Ernest Richardson - Owner - Benjamin Franklin Plumbing (TX)
- id=45: Jason Rabbino - CEO - Sila Services / Boston Standard
- id=60: Joseph Wood - Founder/President - Boston Standard Company
- id=78: Randy Cody - Owner/CEO - Cody & Sons Plumbing

## Tips
1. Always check for filters on the Google Sheet before querying
2. The Rust backend now auto-clears filters before SELECT/UPDATE/DELETE
3. Use company website to determine state for Whitepages search
4. If no exact match, note this with LOW confidence rather than skipping
5. Document your reasoning in WP Notes for future reference

## Browser Navigation with BrowserMCP

**Use the `browsermcp` MCP tool** for navigating Whitepages. This tool controls a real browser session and avoids CAPTCHA issues that occur with screenshot/fetch tools.

### BrowserMCP Workflow
1. Use `browser_navigate` to go to the Whitepages URL
2. Use `browser_snapshot` to see the page content and element references
3. Use `browser_click` to click on profile links (use the `ref` from snapshot)
4. Extract phone numbers, addresses, emails from the snapshot data

### Example Commands
```
browser_navigate: https://www.whitepages.com/name/Arnold-Bowen/GA
browser_snapshot  (to see results)
browser_click: ref=s1e299, element="Profile link"
```

## Known Limitations
- **Screenshot MCP**: The screenshot-full-page-mcp tool hits Cloudflare CAPTCHA. Use browsermcp instead.
- **Rate Limiting**: Whitepages may rate limit requests. Space out searches if you encounter blocks.
- **Premium Account**: You have ~4989 credits remaining. Each profile view may use credits.

## Fallback: Manual Enrichment
If browsermcp is unavailable:
1. Open browser manually to: `https://www.whitepages.com/name/{First}-{Last}/{State}`
2. Solve the CAPTCHA if prompted
3. Copy the relevant data (name, address, phones, age, etc.)
4. Use `sheetql-chirho` CLI to UPDATE or INSERT the data

---
**JESUS CHRIST IS LORD**
