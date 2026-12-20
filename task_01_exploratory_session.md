# Lab 12 - Task 1: 60-minute Exploratory Test Session (Search Feature)

## Exploration areas

| Area | Test Ideas | Expected Behaviour |
|---|---|---|
| Empty Search | Submit with an empty field and with spaces only. | The system should not crash; it should show helpful validation or a suitable default result. |
| Special Characters | Search: @#$%^&amp;*()&lt;&gt;{}[]\|\ | The page should handle the characters safely and remain usable. |
| Very Long Input | Enter a 1000+ character search query. | The application should handle or limit the input without crashing. |
| SQL Injection | ' OR 1=1 -- , DROP TABLE products; | Input should be treated as search text, not as a database command. |
| XSS Attack | &lt;script&gt;alert('XSS')&lt;/script&gt; | The input should not execute as script in the browser. |
| Unicode / Emoji | Search with Arabic, Chinese and emoji characters. | The text should be accepted or safely handled without display corruption. |
| Pagination | Test first, last and middle pages of results. | The correct result page should load and navigation should work. |
| No Results | Search for gibberish and check the empty state. | A clear no-results message should appear. |
| Case Sensitivity | Search the same query in different letter cases. | Results should follow the website's intended case-handling rule. |
| Performance | Compare response time for broad and narrow queries. | Search should return results within an acceptable time. |

## Session note template

| Field | Value |
|---|---|
| Charter | Explore the search feature of a sample e-commerce website, focusing on edge cases and security. |
| Tester | Student / Tester |
| Date/Time | To be filled on the actual test date. |
| Duration | 60 minutes (as required by the lab task). |
| Areas Covered | Empty search, special characters, long input, SQL injection, XSS, Unicode/emoji, pagination, no results, case sensitivity and response time. |
| Bugs Found | No confirmed live bugs recorded in this sample. Two near-miss observations are documented below. |
| Questions/Issues | Does the website define a maximum search length? Should searches be case-sensitive? What is the expected behaviour for an empty query? |
| Remaining Risk | Actual behaviour still needs to be checked in different browsers, on mobile screens and with a larger set of search terms. |

## Session plan

| Time | Activity |
|---|---|
| 0–5 minutes | Open the selected e-commerce website and understand the search field and normal search behaviour. |
| 5–12 minutes | Try an empty search and a search containing only spaces. |
| 12–20 minutes | Try special characters and a very long search phrase. |
| 20–30 minutes | Check SQL injection-like text and an XSS test string as ordinary search input. |
| 30–38 minutes | Try Arabic, Chinese and emoji characters. |
| 38–46 minutes | Check pagination and search terms that should return no results. |
| 46–53 minutes | Compare uppercase and lowercase searches. |
| 53–60 minutes | Observe response time, write session notes and review possible issues. |

This is a suggested time-box and session record. It should be followed on a real e-commerce website and updated with the website name, date and actual observations.
