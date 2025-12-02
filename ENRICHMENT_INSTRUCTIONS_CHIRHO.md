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

### Step 2: Get Company Location (Domain Info Tool First)
**Try the domain-info MCP tool first** to get company location:
- If successful, use the city/state returned for Whitepages search
- If **domain-info returns blank/error**, then manually visit the company website

### Step 2b: If Needed - Visit Company Website for Location
Only if domain-info fails, visit the company website to:
- **Locate company headquarters address** (city, state) — essential for Whitepages search
- **Check "About Us" / "Contact" sections** for location information
- **Identify the contact role** — confirm they are a decision-maker (CEO, Owner, President, Founder, Partner)

**Decision-maker vs. support staff**:
- ✅ **Target**: CEO, Owner, President, Founder, Partners (people who can make selling decisions)
- ✅ **Secondary**: VP, General Manager, Operations Manager (significant authority)
- ❌ **Avoid**: Administrative staff, Receptionists, Customer Service, Marketing Coordinators, Office Managers
- ❌ **Skip**: Directors of Communications/HR/Finance/Marketing unless they have ownership stake

**Important**: Only proceed with enrichment if you have sufficient location information. Skip contacts where company location cannot be determined.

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

### Step 5b: Visit Profile for HIGH Confidence Matches
**Important**: When you've assigned HIGH or MEDIUM confidence, click the profile link to view the full profile page. This will show:
- Full, unmasked phone numbers (not asterisked)
- Complete email addresses (not partially masked)
- Additional contact details and verification information
- Work history and related people

This ensures you capture complete contact data without asterisks in phone/email fields.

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

### Completed Enrichments (15 total)

#### Initial Batch (8 contacts - 2025-11-XX)
- [x] id=3: Kelli Evans (Quality Heating) - HIGH
- [x] id=4: James Hyland (Prime Plumbing) - MEDIUM
- [x] id=5: Rachel Egner (Steve's Plumbing) - HIGH
- [x] id=6: Deanna Marsh (Capps Plumbing) - LOW
- [x] id=7: Melvin Music (Keep Smiling) - HIGH
- [x] id=93: Andrew Meresse (A&E Plumbing, OR) - LOW (no match in OR)
- [x] id=90: Nicholas Spina (All Masters Plumbing, TX) - LOW (no match in TX)
- [x] id=122: Arnold Bowen (Bowen's Septic Tank, GA) - HIGH (phone matches company)

#### Second Batch (3 contacts - 2025-11-XX)
- [x] id=49: Gordon Schroll (ABC Plumbing, FL) - LOW (no match in FL)
- [x] id=101: Rick Baker (Baker & Sons Plumbing) - LOW (too many candidates)
- [x] id=45: Jason Rabbino (Sila Services) - HIGH - COMPLETE

#### Latest Batch - Full Profile Data (4 contacts - 2025-12-01)
Profile visits completed to capture unmasked phone/email data:
- [x] id=80: David Armbrust (Armbrust Plumbing, IL) - HIGH - COMPLETE
  - Company email: darmbrust@armbrustplumbing.com confirmed
  - 7 phone numbers extracted, 4 emails

- [x] id=58: Ernest Richardson (Benjamin Franklin Plumbing, TX) - MEDIUM - COMPLETE
  - Age 75, Houston location matches service area
  - 1 phone number, no email addresses found

- [x] id=60: Joseph Wood (Boston Standard Company, MA) - HIGH - COMPLETE
  - Company email: jwood@bostonstandardplumbing.com confirmed
  - 9 phone numbers extracted, 3 emails (including business email)

- [x] id=78: Randy Cody (Cody & Sons Plumbing, SC) - MEDIUM - COMPLETE
  - Age 72, lived at current address for 39 years (business owner indicator)
  - 1 phone number, no email addresses found

## Summary & Key Learnings

### Enrichment Workflow
1. **Preparation**: Query Google Sheet to find unenriched CEO/Owner/President/Founder contacts with websites
2. **Company Location**: Use domain info MCP tool or website to determine company city/state
3. **Search**: Navigate Whitepages with state-filtered search (e.g., `/name/FirstName-LastName/StateAbbr`)
4. **Evaluation**: Identify best match using location, age (35-70 typical), job title, and address history
5. **Confidence Assignment**: Assign HIGH/MEDIUM/LOW based on verification evidence
6. **Profile Visit**: For HIGH or MEDIUM confidence, visit full profile to access unmasked contact data
7. **Data Extraction**: Capture all phone numbers, emails, and verification notes from profile
8. **Database Update**: Use `sheetql-chirho` CLI to update Google Sheet with complete data
9. **Documentation**: Note enrichment date and reason for confidence level in WP Notes field

### Key Findings & Best Practices
- **Domain-Info Tool First**: Always try the domain-info MCP tool first to get company location. Only visit website manually if domain-info fails.
- **Location Required**: Only enrich contacts where company location (city, state) can be determined. Skip if location cannot be found.
- **Decision-Maker Selection**: Focus on CEO/Owner/President/Founder/Partner level. Skip administrative staff, secretaries, and support personnel — they cannot authorize sales.
- **Full Profiles Essential**: Search results mask phone/email with asterisks (e.g., "ar****@ameritech.net"). Full profiles show complete unmask data
- **Company Email Verification**: When contact has company email address (e.g., jwood@bosonstandardplumbing.com), this is HIGH confidence confirmation
- **Business Owner Indicators**: Long residence (39+ years), age 65-75+, and location stability suggest business ownership
- **Multiple Contacts Same Name**: Can find 40+ people with same name. Use location + company service area + age to disambiguate
- **Email Availability**: Not all business owners have email addresses listed publicly. Some have only phone. Document "no email found" clearly
- **Related Contacts**: Whitepages shows family members and associates. Use these to verify relationships within family businesses
- **Administrative Role Exclusion**: Titles like "Office Manager," "Administrative Assistant," "Marketing Coordinator," "Director of HR/Communications" are not decision-makers. These roles exist to manage operations, not to sell companies.

### Enrichment Results Summary (as of 2025-12-01)
- **Total Contacts Enriched**: 15
- **HIGH Confidence**: 5 contacts (with company email or multiple confirmations)
- **MEDIUM Confidence**: 4 contacts (location/age match, no job title confirmation)
- **LOW Confidence**: 6 contacts (no match found or too many candidates)
- **Complete Data Extraction**: 4 most recent contacts (id=80, 58, 60, 78) have full unmasked phone/email data from profile visits

## Important: Using Global SheetQL CLI

**ALWAYS use the global CLI version for commands:**
```bash
sheetql-chirho --query-chirho "SELECT ..."
sheetql-chirho --query-chirho "UPDATE ..."
```

**DO NOT use the full path:**
```bash
# ❌ WRONG - Don't use full path
cd /Users/hallelujah/dev-aleluya/personal-aleluya/google-sheets-as-sql-chirho && node cli-chirho.js ...
```

The global `sheetql-chirho` command is symlinked from `~/bin-chirho/` and includes automatic environment variable loading. This makes commands cleaner and ensures proper `.env` file sourcing.

### CLI Command Examples

**Find next contacts to enrich:**
```bash
sheetql-chirho --query-chirho "SELECT id_chirho, \"First Name\", \"Last Name\", \"Company Name\", \"Title\", \"Website\" FROM \"LJ 1 Chirho\" WHERE \"WP Confidence\" = '' LIMIT 30"
```

**Update single contact with data:**
```bash
sheetql-chirho --query-chirho "UPDATE \"LJ 1 Chirho\" SET \"WP Full Name\" = 'John Doe', \"WP Address\" = '123 Main St', \"WP Phones\" = '(555) 123-4567', \"WP Confidence\" = 'high' WHERE id_chirho = '1'"
```

## Tips
1. **Try domain-info tool first** — efficient way to get company location without manual browsing
2. **Only visit website if domain-info fails** — don't waste time on manual lookups if the tool works
3. **Only enrich if you have location** — skip contacts where company location cannot be determined
4. Filter out non-decision-makers (secretaries, admin staff, customer service) — they cannot authorize sales
5. Always check for filters on the Google Sheet before querying
6. The Rust backend now auto-clears filters before SELECT/UPDATE/DELETE
7. If no exact match on Whitepages, note this with LOW confidence rather than skipping
8. Document your reasoning in WP Notes for future reference
9. When updating the sheet, use single-line UPDATE commands to avoid syntax errors
10. Use BrowserMCP tools instead of screenshot tools to avoid CAPTCHA blocks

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
- **Premium Account**: Approximately 4983 credits remaining (after 4 profile visits on 2025-12-01). Each profile view uses 1-2 credits.
- **Email Limitations**: Some business owners don't have email addresses publicly listed on Whitepages. Rely on company website or LinkedIn for email discovery.

## Fallback: Manual Enrichment
If browsermcp is unavailable:
1. Open browser manually to: `https://www.whitepages.com/name/{First}-{Last}/{State}`
2. Solve the CAPTCHA if prompted
3. Copy the relevant data (name, address, phones, age, etc.)
4. Use `sheetql-chirho` CLI to UPDATE or INSERT the data

## Next Steps & Future Enrichments

### Immediate Tasks
1. Continue enriching remaining unenriched CEO/Owner/President/Founder contacts
2. Run query to find next batch of contacts with `WP Confidence = ''`
3. Prioritize contacts with company emails found on websites
4. Monitor Whitepages premium account credits (currently ~4983 remaining)

### Process Improvements
- Consider batch processing 5-10 contacts at a time for efficiency
- Document any rate limiting issues encountered and timing gaps
- Update credit count after each enrichment session
- Cross-reference LinkedIn for company email and phone number verification

### Data Quality Checks
- Verify that HIGH confidence matches have company email or multiple confirmations
- Ensure all phone numbers are properly formatted (with area codes)
- Document "no email found" cases clearly so they're not searched again
- Check for duplicate enrichments to avoid re-processing

---
**JESUS CHRIST IS LORD**
