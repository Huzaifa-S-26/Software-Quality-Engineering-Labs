# Lab 08 - Task 2: Account Lockout Test Cases (after 5 failed attempts)

| TC# | Test Description | Steps / Input | Expected Result |
|---|---|---|---|
| TC11 | Five consecutive failed attempts | Enter an incorrect password five times for the same account. | The system applies its configured lockout or protection policy after the fifth failed attempt. |
| TC12 | Correct password after lockout | After the account is locked, enter the correct password. | Login remains blocked until the lockout period ends or the account is unlocked through the approved process. |
| TC13 | Lockout message | Try to log in after the lockout threshold. | A clear message is displayed without revealing sensitive account information. |
| TC14 | Lockout duration | Wait for the configured lockout period and try again. | Access is restored only according to the system's documented policy. |
