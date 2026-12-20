# Lab 11 - Task 1: RTM for E-commerce Registration Form

## Sample RTM (Student Portal Login, from lab manual)

| Req ID | Requirement | Test Case ID | Test Description | Status | Coverage |
|---|---|---|---|---|---|
| REQ-01 | User shall login with valid credentials | TC-01 | Valid Login Test | Passed | 100% |
| REQ-01 | User shall login with valid credentials | TC-09 | Case sensitivity | Passed | 100% |
| REQ-02 | System shall reject invalid credentials | TC-02 | Wrong password | Passed | 100% |
| REQ-02 | System shall reject invalid credentials | TC-03 | Wrong username | Passed | 100% |
| REQ-03 | Required fields shall show error if empty | TC-04 | Empty username | Passed | 100% |
| REQ-03 | Required fields shall show error if empty | TC-05 | Empty password | Passed | 100% |
| REQ-04 | System shall prevent SQL injection | TC-07 | SQL injection test | Passed | 100% |
| REQ-05 | Remember Me shall persist session | TC-10 | Remember Me test | Not Run | 0% |

## RTM - Registration form

Answer: The following RTM is for a sample e-commerce registration form.

| Req ID | Requirement | Test Case ID | Test Description | Status | Coverage |
|---|---|---|---|---|---|
| REG-01 | User can enter first and last name. | REG-TC01 | Enter valid name fields. | Covered | 100% |
| REG-02 | Email address must have a valid format. | REG-TC02 | Enter valid and invalid email formats. | Covered | 100% |
| REG-03 | Email address must be unique. | REG-TC03 | Register using an email already in use. | Covered | 100% |
| REG-04 | Password must meet the stated length rule. | REG-TC04 | Try short and valid-length passwords. | Covered | 100% |
| REG-05 | Confirm password must match password. | REG-TC05 | Enter matching and non-matching values. | Covered | 100% |
| REG-06 | Phone number must accept valid format. | REG-TC06 | Enter valid and invalid phone numbers. | Covered | 100% |
| REG-07 | Terms and conditions must be accepted. | REG-TC07 | Submit without checking the terms box. | Covered | 100% |
| REG-08 | Verification code must be checked. | — | No test case assigned yet. | Not Covered | 0% |
| REG-09 | Successful registration should show confirmation. | REG-TC09 | Complete registration with valid details. | Covered | 100% |
