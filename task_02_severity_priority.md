# Lab 10 - Task 2: Severity and Priority Classification

## Severity vs Priority reference

| Level | Severity | Priority |
|---|---|---|
| Critical | System crash, data loss or security breach. | Fix immediately; blocks release. |
| High | Major feature is broken and there is no workaround. | Fix in the current sprint. |
| Medium | Feature is partly broken but a workaround exists. | Fix in the next sprint. |
| Low | Minor user-interface or cosmetic issue. | Fix when time permits. |

Severity describes how serious the defect is for the system. Priority describes how soon the team should fix it. A defect can have high severity but a different priority depending on release needs.

## Classification

| Bug ID | Severity | Priority | Justification |
|---|---|---|---|
| BUG-101 | Medium | Medium | Search is an important feature, but users may still browse categories or use another route. |
| BUG-102 | High | High | Weak password validation can reduce account security, so it should be fixed promptly. |
| BUG-103 | Medium | High | The issue affects cart accuracy and may cause users to abandon an order, so it deserves quick attention. |
