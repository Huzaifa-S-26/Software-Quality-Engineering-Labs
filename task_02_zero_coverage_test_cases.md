# Lab 11 - Task 2: Requirements with 0% Coverage

REG-08 has 0% coverage because no test case was assigned. The following test cases are added to cover it.

| Test Case ID | Test Description | Test Steps | Expected Result |
|---|---|---|---|
| REG-TC08A | Empty verification code | Leave the verification code field empty and submit the form. | Registration is blocked and a required-code message appears. |
| REG-TC08B | Incorrect verification code | Enter an incorrect code and submit. | The code is rejected and the user is asked to try again. |
| REG-TC08C | Correct verification code | Enter the current valid code and submit. | The code is accepted and the registration process continues. |

After adding REG-TC08A to REG-08, the requirement has test coverage. The other two tests provide additional coverage for incorrect and correct code handling.
