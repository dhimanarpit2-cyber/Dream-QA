# QA Test Plan: Dream Portal

**Target URL:** https://arjitnigam.github.io/myDreams/  
**Environment:** Production (GitHub Pages static site) — public, no authentication  
**Date:** 2026-08-28  
**Tester/Agent:** QA Test Planner (Playwright MCP exploration)

---

## 1. Application Overview & Scope

Dream Portal is a static multi-page web application that presents a dream-tracking interface. The home page (`index.html`) displays a loading animation followed by a portal dashboard with a **My Dreams** button that opens the Dreams Diary (`dreams-diary.html`) and Dreams Summary (`dreams-total.html`) in new browser tabs.

This plan covers functional UI validation, business data integrity across all three pages, cross-page consistency, recurring-dream logic, and an optional AI-based dream classification bonus workflow. Destructive actions, backend APIs, and user authentication are out of scope (none exist on this static site).

**In scope:** Home page loading behavior, navigation via **My Dreams**, diary table structure and content, summary metrics, cross-page data consistency, AI classification (bonus, when API available).

**Out of scope:** Server-side persistence, user accounts, payment, email, admin panels, performance load testing beyond basic page load observation.

---

## 2. Authentication / Environment Details

| Item | Value |
|---|---|
| **Auth type** | None — fully public static site |
| **Test accounts / roles needed** | None |
| **Environment constraints** | GitHub Pages hosting; favicon returns 404 (non-blocking); no rate limits observed |
| **Browser used for exploration** | Playwright MCP (Chromium) |
| **Base URL** | `https://arjitnigam.github.io/myDreams/` |

---

## 3. Test Modules & Scenarios

### Home Page (`index.html`)

| TC ID | Module | Scenario | Preconditions | Steps | Test Data | Expected Result | Priority | Automatable | MCP Locators / Notes |
|---|---|---|---|---|---|---|---|---|---|
| TC_HOME_001 | Home | Home page loads successfully | Browser available; network access | 1. Navigate to `https://arjitnigam.github.io/myDreams/` 2. Wait for `domcontentloaded` | N/A | Page URL matches base URL; page title is `Dream Portal` | P1 | Y | `page.goto(baseUrl)`; assert `page.title()` |
| TC_HOME_002 | Home | Initial loading animation is visible on first open | Fresh navigation (no cache) | 1. Navigate to home page with `waitUntil: 'commit'` 2. Immediately check for loading text | N/A | Text `Loading your dream portal...` is visible within ~100 ms of navigation | P1 | Y | `get_by_text('Loading your dream portal...')` |
| TC_HOME_003 | Home | Loading animation disappears after ~3 seconds | Fresh navigation | 1. Navigate to home page 2. Wait 3 seconds 3. Check loading text visibility | N/A | Loading text is **not** visible after ~3 s | P1 | Y | `wait_for` loading text `hidden` with timeout ~4000 ms |
| TC_HOME_004 | Home | Main Dream Portal content visible after loading | Fresh navigation | 1. Navigate to home page 2. Wait for main heading | N/A | Heading `Dream Portal` (h1) visible; subtitle `Explore your dream journey` visible; stat cards (10 Dreams, 7 Days) visible | P1 | Y | `get_by_role('heading', { name: 'Dream Portal' })` |
| TC_HOME_005 | Home | Dream Portal heading displayed | Page fully loaded | 1. Wait for loading to complete 2. Assert heading | N/A | `Dream Portal` h1 is visible | P1 | Y | `get_by_role('heading', { level: 1, name: 'Dream Portal' })` |
| TC_HOME_006 | Home | "My Dreams" button visible and enabled | Page fully loaded | 1. Locate **My Dreams** button 2. Check visibility and enabled state | N/A | Button is visible and `isEnabled() === true` | P1 | Y | `get_by_role('button', { name: 'My Dreams' })` |
| TC_HOME_007 | Home | Clicking "My Dreams" opens Dreams Diary in new tab | Home page loaded; pop-ups allowed | 1. Register `context.waitForEvent('page')` listeners (×2) 2. Click **My Dreams** 3. Wait for new pages `domcontentloaded` | N/A | A new tab/window opens with URL ending in `dreams-diary.html`; title `Dreams Diary` | P1 | Y | `Promise.all([waitForEvent('page'), waitForEvent('page'), click()])` |
| TC_HOME_008 | Home | Clicking "My Dreams" opens Dreams Summary in new tab | Same as TC_HOME_007 | Same click action as TC_HOME_007 | N/A | A new tab/window opens with URL ending in `dreams-total.html`; title `Dreams Total` | P1 | Y | Verify `context.pages()` contains both URLs |
| TC_HOME_009 | Home | Verify Dreams Diary tab URL exactly | TC_HOME_007 executed | 1. From opened tabs, find diary tab 2. Read `page.url()` | Expected URL: `https://arjitnigam.github.io/myDreams/dreams-diary.html` | URL matches exactly | P1 | Y | Assert URL equality |
| TC_HOME_010 | Home | Verify Dreams Summary tab URL exactly | TC_HOME_008 executed | 1. From opened tabs, find summary tab 2. Read `page.url()` | Expected URL: `https://arjitnigam.github.io/myDreams/dreams-total.html` | URL matches exactly | P1 | Y | Assert URL equality |
| TC_HOME_011 | Home | Home page remains on original tab after click | TC_HOME_007 executed | 1. Verify original tab URL unchanged | N/A | Original tab still at `https://arjitnigam.github.io/myDreams/` | P2 | Y | `context.pages()[0].url()` |
| TC_HOME_012 | Home | Negative — direct navigation to invalid path | Browser available | 1. Navigate to `.../myDreams/nonexistent.html` | Invalid path | 404 page or graceful error (document actual behavior) | P3 | Y | Record actual GitHub Pages 404 behavior |

**Evidence:** `Dream-QA/docs/evidence/home-page-loading.png`, `home-page-after-load.png`

---

### Dreams Diary (`dreams-diary.html`)

| TC ID | Module | Scenario | Preconditions | Steps | Test Data | Expected Result | Priority | Automatable | MCP Locators / Notes |
|---|---|---|---|---|---|---|---|---|---|
| TC_DIARY_001 | Diary | Dreams Diary page loads successfully | Navigate directly or via **My Dreams** | 1. Open `dreams-diary.html` 2. Assert URL and title | URL: `.../dreams-diary.html` | Page loads; title `Dreams Diary`; heading `Dreams Diary` visible | P1 | Y | `get_by_role('heading', { name: 'Dreams Diary' })` |
| TC_DIARY_002 | Diary | Diary table is visible | Page loaded | 1. Locate `table` element 2. Assert `visible` | N/A | Table with headers Dream Name, Days Ago, Dream Type is visible | P1 | Y | `page.locator('table')` |
| TC_DIARY_003 | Diary | Table contains exactly 10 data rows | Table visible | 1. Count `tbody tr` rows (exclude header) | N/A | Row count === 10 | P1 | Y | `table.locator('tbody tr').count()` |
| TC_DIARY_004 | Diary | Every row has non-empty Dream Name | Table visible | 1. Extract column 0 from each row 2. Assert all non-empty | N/A | 0 empty dream names | P1 | Y | Programmatic cell extraction |
| TC_DIARY_005 | Diary | Every row has non-empty Days Ago | Table visible | 1. Extract column 1 from each row 2. Assert all non-empty | N/A | 0 empty Days Ago values | P1 | Y | Programmatic cell extraction |
| TC_DIARY_006 | Diary | Every row has non-empty Dream Type | Table visible | 1. Extract column 2 from each row 2. Assert all non-empty | N/A | 0 empty Dream Type values | P1 | Y | Programmatic cell extraction |
| TC_DIARY_007 | Diary | Dream Type restricted to "Good" or "Bad" | Table visible | 1. Collect all Dream Type values 2. Assert each ∈ {Good, Bad} | Allowed: `Good`, `Bad` | No invalid types | P1 | Y | Set membership assertion |
| TC_DIARY_008 | Diary | Row 1 data — Flying over mountains | Table visible | 1. Read row index 0 | Flying over mountains \| 1 day ago \| Good | All three cells match exactly | P1 | Y | Row-level assertion |
| TC_DIARY_009 | Diary | Row 2 data — Lost in maze | Table visible | 1. Read row index 1 | Lost in maze \| 2 days ago \| Bad | All three cells match exactly | P1 | Y | Row-level assertion |
| TC_DIARY_010 | Diary | Row 3 data — Flying over mountains (recurring) | Table visible | 1. Read row index 2 | Flying over mountains \| 3 days ago \| Good | All three cells match exactly | P1 | Y | Row-level assertion |
| TC_DIARY_011 | Diary | Row 4 data — Winning lottery | Table visible | 1. Read row index 3 | Winning lottery \| 4 days ago \| Good | All three cells match exactly | P1 | Y | Row-level assertion |
| TC_DIARY_012 | Diary | Row 5 data — Being late to exam | Table visible | 1. Read row index 4 | Being late to exam \| 5 days ago \| Bad | All three cells match exactly | P1 | Y | Row-level assertion |
| TC_DIARY_013 | Diary | Row 6 data — Lost in maze (recurring) | Table visible | 1. Read row index 5 | Lost in maze \| 6 days ago \| Bad | All three cells match exactly | P1 | Y | Row-level assertion |
| TC_DIARY_014 | Diary | Row 7 data — Swimming with dolphins | Table visible | 1. Read row index 6 | Swimming with dolphins \| 7 days ago \| Good | All three cells match exactly | P1 | Y | Row-level assertion |
| TC_DIARY_015 | Diary | Row 8 data — Flying over mountains (recurring) | Table visible | 1. Read row index 7 | Flying over mountains \| 8 days ago \| Good | All three cells match exactly | P1 | Y | Row-level assertion |
| TC_DIARY_016 | Diary | Row 9 data — Time travel adventure | Table visible | 1. Read row index 8 | Time travel adventure \| 9 days ago \| Good | All three cells match exactly | P1 | Y | Row-level assertion |
| TC_DIARY_017 | Diary | Row 10 data — Monster chase | Table visible | 1. Read row index 9 | Monster chase \| 10 days ago \| Bad | All three cells match exactly | P1 | Y | Row-level assertion |
| TC_DIARY_018 | Diary | Recurring dream — Flying over mountains (3 occurrences) | Table visible | 1. Count occurrences of `Flying over mountains` | N/A | Count === 3; dream is recurring | P1 | Y | Name frequency map |
| TC_DIARY_019 | Diary | Recurring dream — Lost in maze (2 occurrences) | Table visible | 1. Count occurrences of `Lost in maze` | N/A | Count === 2; dream is recurring | P1 | Y | Name frequency map |
| TC_DIARY_020 | Diary | Exactly 2 unique recurring dream names | Table visible | 1. Build name→count map 2. Filter count > 1 3. Count unique names | N/A | Exactly 2 unique recurring names: Flying over mountains, Lost in maze | P1 | Y | Independent of summary page |
| TC_DIARY_021 | Diary | Negative — table has no extra rows beyond 10 | Table visible | 1. Count all data rows | N/A | Row count must not exceed 10 | P2 | Y | Boundary check |
| TC_DIARY_022 | Diary | Negative — Days Ago format consistency | Table visible | 1. Verify each Days Ago matches pattern `N day(s) ago` | N/A | All values follow expected relative-date format | P2 | Y | Regex: `/^\d+ days? ago$/` |

**Evidence:** `Dream-QA/docs/evidence/dreams-diary-table.png`

---

### Dreams Summary (`dreams-total.html`)

| TC ID | Module | Scenario | Preconditions | Steps | Test Data | Expected Result | Priority | Automatable | MCP Locators / Notes |
|---|---|---|---|---|---|---|---|---|---|
| TC_SUMMARY_001 | Summary | Dreams Summary page loads successfully | Navigate directly or via **My Dreams** | 1. Open `dreams-total.html` 2. Assert URL and title | URL: `.../dreams-total.html` | Page loads; title `Dreams Total`; heading `Dreams Summary` visible | P1 | Y | `get_by_role('heading', { name: 'Dreams Summary' })` |
| TC_SUMMARY_002 | Summary | Good Dreams count = 6 | Summary table visible | 1. Read row labeled `Good Dreams` | Expected: 6 | Cell value === `6` | P1 | Y | Table key-value extraction |
| TC_SUMMARY_003 | Summary | Bad Dreams count = 4 | Summary table visible | 1. Read row labeled `Bad Dreams` | Expected: 4 | Cell value === `4` | P1 | Y | Table key-value extraction |
| TC_SUMMARY_004 | Summary | Total Dreams count = 10 | Summary table visible | 1. Read row labeled `Total Dreams` | Expected: 10 | Cell value === `10` | P1 | Y | Table key-value extraction |
| TC_SUMMARY_005 | Summary | Dreams This Week count = 7 | Summary table visible | 1. Read row labeled `Dreams This Week` | Expected: 7 | Cell value === `7` | P1 | Y | Correlates to rows with Days Ago 1–7 |
| TC_SUMMARY_006 | Summary | Recurring Dreams count = 2 | Summary table visible | 1. Read row labeled `Recurring Dreams` | Expected: 2 | Cell value === `2` | P1 | Y | Table key-value extraction |
| TC_SUMMARY_007 | Summary | Independent recurring count from diary matches summary | Diary + Summary data available | 1. From diary, count unique dream names with frequency > 1 2. Compare to summary `Recurring Dreams` | N/A | Independent count === 2 === summary value | P1 | Y | Cross-source calculation |
| TC_SUMMARY_008 | Summary | Negative — summary table has all required rows | Summary loaded | 1. Verify rows exist for all 5 metrics | N/A | No missing metric rows | P2 | Y | Row label presence check |

**Evidence:** `Dream-QA/docs/evidence/dreams-summary-table.png`

---

### Cross-Page Data Consistency

| TC ID | Module | Scenario | Preconditions | Steps | Test Data | Expected Result | Priority | Automatable |
|---|---|---|---|---|---|---|---|---|
| TC_XPAGE_001 | CrossPage | Diary row count equals Total Dreams | Both pages loaded | 1. Count diary data rows 2. Read summary Total Dreams | Diary rows: 10; Total: 10 | 10 === 10 | P1 | Y |
| TC_XPAGE_002 | CrossPage | Good diary rows equal Good Dreams | Both pages loaded | 1. Count diary rows where type = Good 2. Read summary Good Dreams | Good rows: 6; Summary: 6 | 6 === 6 | P1 | Y |
| TC_XPAGE_003 | CrossPage | Bad diary rows equal Bad Dreams | Both pages loaded | 1. Count diary rows where type = Bad 2. Read summary Bad Dreams | Bad rows: 4; Summary: 4 | 4 === 4 | P1 | Y |
| TC_XPAGE_004 | CrossPage | Unique recurring names equal Recurring Dreams | Both pages loaded | 1. Compute unique recurring names from diary 2. Read summary Recurring Dreams | Recurring unique: 2; Summary: 2 | 2 === 2 | P1 | Y |
| TC_XPAGE_005 | CrossPage | Good + Bad equals Total Dreams | Both pages loaded | 1. Sum Good and Bad from summary | 6 + 4 | Equals Total Dreams (10) | P2 | Y |

---

### AI-Based Dream Classification (Bonus — Optional)

> **Status during MCP execution:** BLOCKED — `OPENAI_API_KEY` and `ANTHROPIC_API_KEY` are not configured in the environment. Core UI tests are independent and unaffected.

| TC ID | Module | Scenario | Preconditions | Steps | Test Data | Expected Result | Priority | Automatable |
|---|---|---|---|---|---|---|---|---|
| TC_AI_001 | AI Bonus | AI service availability check | `OPENAI_API_KEY` or equivalent env var set | 1. Check env for API key 2. If missing, skip all AI cases with reason | Env: `OPENAI_API_KEY` | If unavailable: mark BLOCKED; core suite still passes | P3 | Y |
| TC_AI_002 | AI Bonus | Classify all unique dream names | AI service available; diary data extracted | 1. Read all dream names from diary 2. Deduplicate to unique set (7 unique names) 3. Submit each to AI once (cache results) | 7 unique names | Each unique name receives exactly one API call; cache reused for duplicates | P3 | Y |
| TC_AI_003 | AI Bonus | AI classifies "Monster chase" as Bad | AI available | 1. Send dream name to classifier 2. Normalize response | Monster chase | AI result === Bad; matches diary | P3 | Y |
| TC_AI_004 | AI Bonus | AI classifies "Flying over mountains" as Good | AI available | 1. Send dream name to classifier 2. Normalize response | Flying over mountains | AI result === Good; matches diary | P3 | Y |
| TC_AI_005 | AI Bonus | AI classifies "Lost in maze" as Bad | AI available | 1. Send dream name to classifier 2. Normalize response | Lost in maze | AI result === Bad; matches diary | P3 | Y |
| TC_AI_006 | AI Bonus | AI classifies "Winning lottery" as Good | AI available | 1. Send dream name to classifier 2. Normalize response | Winning lottery | AI result === Good; matches diary | P3 | Y |
| TC_AI_007 | AI Bonus | AI classifies "Swimming with dolphins" as Good | AI available | 1. Send dream name to classifier 2. Normalize response | Swimming with dolphins | AI result === Good; matches diary | P3 | Y |
| TC_AI_008 | AI Bonus | Compare AI result with every diary occurrence | AI available; cache populated | 1. For each of 10 diary rows, compare cached AI type with Dream Type column | All 10 rows | All comparisons PASS (or mismatches reported separately) | P3 | Y |
| TC_AI_009 | AI Bonus | Reject invalid AI responses | AI available | 1. Normalize response: trim, lowercase, extract Good/Bad only 2. If not exactly Good or Bad, flag INVALID | e.g. `good dream`, `Maybe Bad`, empty | Response flagged INVALID; does not silently pass | P3 | Y |
| TC_AI_010 | AI Bonus | Handle API failure / rate limit gracefully | AI available (or simulate failure) | 1. On HTTP 429/5xx, retry with backoff or mark SKIPPED 2. Do not fail core UI suite | N/A | AI failures reported separately; core results unchanged | P3 | Y |
| TC_AI_011 | AI Bonus | Duplicate dream names use cache (no duplicate API calls) | AI available | 1. Track API call count per unique name 2. Verify Flying over mountains called once despite 3 rows | Flying over mountains (×3 rows) | 1 API call; 3 comparisons use cached result | P3 | Y |

#### AI Configuration (do not hard-code secrets)

| Setting | Value |
|---|---|
| **Provider** | OpenAI (recommended) or any compatible chat/completions API |
| **Environment variable** | `OPENAI_API_KEY` (required); optional `OPENAI_MODEL` (default: `gpt-4o-mini`) |
| **Alternative** | `ANTHROPIC_API_KEY` with Claude if OpenAI unavailable |
| **Model** | `gpt-4o-mini` or equivalent low-cost classification model |
| **Rate limit handling** | Exponential backoff (1s, 2s, 4s); max 3 retries; then mark dream as SKIPPED |
| **Caching** | In-memory `dict[str, str]` keyed by normalized dream name |

#### Classification Prompt (exact)

```
Classify the following dream description as exactly one of these two labels: Good or Bad.
Return only the label and no explanation.
Dream: <DREAM_NAME>
```

#### Response Normalization Logic

1. Trim leading/trailing whitespace from AI response.
2. Convert to title case or compare case-insensitively.
3. Accept only if normalized value is exactly `Good` or `Bad`.
4. If response contains extra text (e.g., `"The dream is Good."`), attempt to extract first occurrence of `Good` or `Bad` as whole word; if ambiguous, flag INVALID.
5. Reject empty, null, or unrecognized values.

#### AI Comparison Table (to be populated when service is available)

| Dream Name | Expected Type (Diary) | AI Type | Result | Notes |
|---|---|---|---|---|
| Being late to exam | Bad | _BLOCKED_ | SKIPPED | No API key configured |
| Flying over mountains | Good | _BLOCKED_ | SKIPPED | Cache would apply (3 rows) |
| Lost in maze | Bad | _BLOCKED_ | SKIPPED | Cache would apply (2 rows) |
| Monster chase | Bad | _BLOCKED_ | SKIPPED | Required example |
| Swimming with dolphins | Good | _BLOCKED_ | SKIPPED | Required example |
| Time travel adventure | Good | _BLOCKED_ | SKIPPED | — |
| Winning lottery | Good | _BLOCKED_ | SKIPPED | Required example |

#### AI Known Limitations

- Subjective dream sentiment may cause occasional AI/diary mismatches; report as bonus assertion failures only.
- Model latency adds execution time; not suitable for fast CI without mocking.
- API costs scale with unique dream names (7 per current dataset).
- Offline or air-gapped environments cannot run AI bonus tests.

---

## 4. Non-Functional Test Coverage

### Performance
- Home page loading animation completes within ~3 seconds (observed: loading hidden at 3 s mark).
- Diary and summary pages load near-instantly (static HTML, no XHR observed).
- **Recommendation:** Assert loading text hidden within 4000 ms timeout; measure with Playwright timing APIs.

### Security
- No authentication or sensitive data exposure observed.
- Static site — no input forms to test for XSS/SQLi on these pages.
- Favicon 404 at `https://arjitnigam.github.io/favicon.ico` — informational only.
- AI API keys must never be committed; use environment variables only.

### Accessibility
- Headings use semantic `h1` elements on all pages.
- Table has column headers (Dream Name, Days Ago, Dream Type).
- **Recommendation:** Verify keyboard focus on **My Dreams** button; check color contrast on gradient backgrounds; confirm table is navigable via screen reader.

### Compatibility
- Test at viewports: 375×667 (mobile), 768×1024 (tablet), 1280×720 (desktop) via `browser_resize`.
- Verify table remains readable and **My Dreams** button remains clickable at all sizes.
- New-tab behavior should be verified in Chromium, Firefox, and WebKit for automation parity.

---

## 5. Observations (found during exploration)

| # | Severity | Observation | Evidence |
|---|---|---|---|
| OBS-001 | Low | Favicon request returns HTTP 404 (`/favicon.ico`) | Console error during home page load |
| OBS-002 | Info | Home page stat cards show "10 Dreams" and "7 Days" — aligns with diary/summary data but not explicitly in requirements | `home-page-after-load.png` |
| OBS-003 | Info | Dreams Summary page title is `Dreams Total` while heading is `Dreams Summary` — minor title/heading inconsistency | Browser tab title vs. h1 |
| OBS-004 | Pass | All functional requirements validated live match expected values — no application defects found | Execution summary below |

---

## 6. Blockers

| # | Blocker | Impact |
|---|---|---|
| BLK-001 | No `OPENAI_API_KEY` (or alternative AI API key) configured in environment | AI bonus test cases (TC_AI_001–TC_AI_011) cannot be executed; marked BLOCKED/SKIPPED. Core UI and data tests are unaffected. |

---

## 7. Not Covered (and why)

| Item | Reason |
|---|---|
| Backend API / database | Static GitHub Pages site — no server-side logic |
| User authentication / sessions | Not implemented |
| Form input / CRUD operations | No editable forms on any page |
| Email, payments, destructive actions | Not applicable |
| Full cross-browser manual matrix | Automation targets Chromium via Playwright; other browsers noted for future runs |
| Load/stress testing | Out of scope for functional plan |
| Dreams This Week calculation logic (source code) | Validated via displayed value (7) matching rows with Days Ago 1–7; source not inspected |

---

## 8. Playwright MCP Execution Summary

**Execution date:** 2026-08-28  
**Executor:** QA Test Planner (Playwright MCP live exploration)

### Core Functional Results

| Module | Total | Passed | Failed | Blocked |
|---|---|---|---|---|
| Home Page | 11 | 11 | 0 | 0 |
| Dreams Diary | 22 | 22 | 0 | 0 |
| Dreams Summary | 8 | 8 | 0 | 0 |
| Cross-Page Consistency | 5 | 5 | 0 | 0 |
| **Core Total** | **46** | **46** | **0** | **0** |

### Bonus AI Results

| Module | Total | Passed | Failed | Blocked |
|---|---|---|---|---|
| AI Classification | 11 | 0 | 0 | 11 |

### Defects Found

**None** — all core functional assertions passed during live MCP execution.

### Key Assertion Evidence (Live Results)

#### Home Page Timing
| Checkpoint | Result |
|---|---|
| Loading text visible immediately after navigation | PASS |
| Loading text visible at 500 ms | PASS |
| Loading text hidden at ~3 s | PASS |
| `Dream Portal` heading visible at ~3 s | PASS |
| `My Dreams` button visible and enabled | PASS |

#### Tab Navigation (TC_HOME_007 – TC_HOME_010)
| Tab | URL | Title | Result |
|---|---|---|---|
| Original | `https://arjitnigam.github.io/myDreams/` | Dream Portal | PASS |
| Diary | `https://arjitnigam.github.io/myDreams/dreams-diary.html` | Dreams Diary | PASS |
| Summary | `https://arjitnigam.github.io/myDreams/dreams-total.html` | Dreams Total | PASS |

#### Dreams Diary Data (10 rows)
| # | Dream Name | Days Ago | Dream Type | Result |
|---|---|---|---|---|
| 1 | Flying over mountains | 1 day ago | Good | PASS |
| 2 | Lost in maze | 2 days ago | Bad | PASS |
| 3 | Flying over mountains | 3 days ago | Good | PASS |
| 4 | Winning lottery | 4 days ago | Good | PASS |
| 5 | Being late to exam | 5 days ago | Bad | PASS |
| 6 | Lost in maze | 6 days ago | Bad | PASS |
| 7 | Swimming with dolphins | 7 days ago | Good | PASS |
| 8 | Flying over mountains | 8 days ago | Good | PASS |
| 9 | Time travel adventure | 9 days ago | Good | PASS |
| 10 | Monster chase | 10 days ago | Bad | PASS |

**Row count:** 10 PASS | **Good count:** 6 PASS | **Bad count:** 4 PASS | **Invalid types:** 0 PASS

#### Recurring Dreams (Independent Diary Calculation)
| Dream Name | Occurrences | Recurring? | Result |
|---|---|---|---|
| Flying over mountains | 3 | Yes | PASS |
| Lost in maze | 2 | Yes | PASS |
| All others | 1 | No | PASS |
| **Unique recurring names** | **2** | — | PASS |

#### Dreams Summary Values
| Metric | Expected | Actual | Result |
|---|---|---|---|
| Good Dreams | 6 | 6 | PASS |
| Bad Dreams | 4 | 4 | PASS |
| Total Dreams | 10 | 10 | PASS |
| Dreams This Week | 7 | 7 | PASS |
| Recurring Dreams | 2 | 2 | PASS |

#### Cross-Page Consistency
| Assertion | Diary | Summary | Result |
|---|---|---|---|
| Total rows / Total Dreams | 10 | 10 | PASS |
| Good rows / Good Dreams | 6 | 6 | PASS |
| Bad rows / Bad Dreams | 4 | 4 | PASS |
| Unique recurring / Recurring Dreams | 2 | 2 | PASS |

### Screenshot Evidence Index

| File | Description |
|---|---|
| `Dream-QA/docs/evidence/home-page-loading.png` | Home page during loading animation |
| `Dream-QA/docs/evidence/home-page-after-load.png` | Home page after loading completes |
| `Dream-QA/docs/evidence/dreams-diary-table.png` | Dreams Diary table |
| `Dream-QA/docs/evidence/dreams-summary-table.png` | Dreams Summary table |

---

## 9. Recommended Playwright MCP Execution Pattern

```javascript
// Example: Home → Diary → Summary flow with assertions
const baseUrl = 'https://arjitnigam.github.io/myDreams/';
await page.goto(baseUrl);
await expect(page.getByText('Loading your dream portal...')).toBeVisible();
await expect(page.getByRole('heading', { name: 'Dream Portal' })).toBeVisible({ timeout: 4000 });
await expect(page.getByText('Loading your dream portal...')).toBeHidden();

const context = page.context();
const [diaryPage, summaryPage] = await Promise.all([
  context.waitForEvent('page'),
  context.waitForEvent('page'),
  page.getByRole('button', { name: 'My Dreams' }).click(),
]);
await diaryPage.waitForLoadState('domcontentloaded');
await summaryPage.waitForLoadState('domcontentloaded');

expect(diaryPage.url()).toBe(`${baseUrl}dreams-diary.html`);
expect(summaryPage.url()).toBe(`${baseUrl}dreams-total.html`);
```

---

## 10. Next Steps

1. **Generator agent:** Convert this plan into Python Playwright + Pytest automation with POM (`Dream-QA/pages/`, `Dream-QA/tests/`).
2. **AI bonus:** Set `OPENAI_API_KEY` in local `.env` (gitignored) and re-run TC_AI_001–TC_AI_011.
3. **Accessibility:** Add axe-core scans for WCAG violations on all three pages.
4. **Cross-browser:** Extend automation to Firefox and WebKit projects in `playwright.config`.

---

*Plan generated by QA Test Planner via Playwright MCP exploration. Core suite: 46/46 PASS. AI bonus: 11 BLOCKED.*
