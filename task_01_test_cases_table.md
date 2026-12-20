# Lab 08 - Task 1: Login Page Test Cases

Execute all 10 test cases and fill in the Pass/Fail status.

| TC# | Test Description | Input | Expected Result | Status |
|---|---|---|---|---|
| TC01 | Valid Login | admin / admin123 | Dashboard loads | Not Run |
| TC02 | Invalid Password | admin / wrongpass | Error message shown | Not Run |
| TC03 | Invalid Username | wrong / admin123 | Error message shown | Not Run |
| TC04 | Empty Username | (blank) / admin123 | Required field error | Not Run |
| TC05 | Empty Password | admin / (blank) | Required field error | Not Run |
| TC06 | Both Fields Empty | (blank) / (blank) | Both field errors | Not Run |
| TC07 | SQL Injection | ' OR '1'='1 | Login rejected | Not Run |
| TC08 | Max Length Input | 300 character string | Field limit enforced; application remains stable | Not Run |
| TC09 | Case Sensitivity | ADMIN / admin123 | Username case handling follows application rules; incorrect case should not bypass authentication | Not Run |
| TC10 | Remember Me | Check + valid login | Session persisted according to the Remember Me setting | Not Run |

Status note: “Not Run” is used because these cases need to be executed on the target login page. After execution, change each status to Pass or Fail and attach evidence where required.


Answer: The ten test cases are listed in the table above. Their current status is Not Run because actual execution requires opening the target application in a browser. Once executed, mark Pass if the actual result matches the expected result; otherwise mark Fail and create a bug report.

