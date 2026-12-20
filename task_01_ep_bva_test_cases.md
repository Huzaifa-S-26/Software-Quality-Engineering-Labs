# Lab 09 - EP & BVA Test Cases (Registration Form Age Field, valid range 18-60)

| TC# | Technique | Input | Partition | Expected | Status |
|---|---|---|---|---|---|
| TC01 | EP | 0 | Invalid (&lt;18) | Error | Not Run |
| TC02 | EP | 25 | Valid (18–60) | Accepted | Not Run |
| TC03 | EP | 75 | Invalid (&gt;60) | Error | Not Run |
| TC04 | BVA | 17 | Lower − 1 | Error | Not Run |
| TC05 | BVA | 18 | Lower Bound | Accepted | Not Run |
| TC06 | BVA | 19 | Lower + 1 | Accepted | Not Run |
| TC07 | BVA | 59 | Upper − 1 | Accepted | Not Run |
| TC08 | BVA | 60 | Upper Bound | Accepted | Not Run |
| TC09 | BVA | 61 | Upper + 1 | Error | Not Run |
| TC10 | EP | -5 | Negative | Error | Not Run |

The manual states that this test case table is the complete deliverable for this lab. The table above contains all ten cases, their techniques, input values, partitions and expected results. Status is Not Run until the age field is tested in an actual registration form.
