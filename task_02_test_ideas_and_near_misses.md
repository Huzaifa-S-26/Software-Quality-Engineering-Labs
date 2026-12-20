# Lab 12 - Task 2: Test Ideas and Near-Misses

Five or more test ideas for the session are listed below. The two findings are written as near-misses, not confirmed bugs, because no live website execution is claimed in this document.

| No. | Test Idea | What to Observe | Sample Near-Miss / Observation |
|---|---|---|---|
| 1 | Submit an empty search. | Check whether the page gives feedback or behaves unexpectedly. | Near-miss 1: If an empty search simply reloads the page without guidance, users may not know what happened. Confirm whether this is the intended design. |
| 2 | Enter spaces only. | Check whether spaces are trimmed before searching. | A spaces-only query should ideally be treated like an empty query. |
| 3 | Enter a very long query. | Check for freezing, layout overflow or a clear input limit. | The page should remain responsive and should not break its layout. |
| 4 | Enter an XSS test string. | Check whether the string is displayed as text or executed. | The script must not execute. Any execution would be a security defect. |
| 5 | Search for a term with no matching products. | Check the empty-state message and recovery options. | Near-miss 2: If no-results feedback is very subtle or missing, users may think the search is still loading. Confirm on the live site. |
| 6 | Use pagination. | Check first, middle and last result pages. | Page navigation should not show duplicate or missing results. |
| 7 | Search in different cases. | Compare a lowercase query with an uppercase query. | Results should be consistent with the website's documented behaviour. |
