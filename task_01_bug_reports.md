# Lab 10 - Task 1: Bug Reports

## Bug report template (sample from lab manual)

| Field | Sample Description |
|---|---|
| Bug ID | BUG-001 |
| Title | Login page accepts blank password |
| Project | Student Portal v2.1 |
| Module | Authentication |
| Reported By | QA Engineer |
| Date | 2025-09-15 |
| Severity | Critical |
| Priority | High |
| Environment | Chrome 124 \| Windows 11 \| Test Server |
| Build Version | v2.1.0-beta |
| Status | Open |
| Steps to Reproduce | 1. Open login page. 2. Enter a valid username. 3. Leave the password blank. 4. Click Login. |
| Expected Result | Validation error: “Password is required”. |
| Actual Result | The sample defect states that the user is logged in without entering a password. |
| Attachments | screenshot_bug001.png, error_log.txt |

This is the sample report supplied in the lab manual. It is an example of the report format, not a claim that this defect was found in a live student portal.


## Practice bug reports

Sample practice answer: The following three reports are written as realistic examples for common website functions. They must be verified on three selected websites before being submitted as defects actually found.

### BUG-101: Search results page displays an empty page after submitting a valid product name
| Bug Report Field | Details |
|---|---|
| Bug ID | BUG-101 |
| Title | Search results page displays an empty page after submitting a valid product name |
| Project | Sample E-commerce Website A |
| Module | Product Search |
| Reported By | Student / Tester |
| Date | To be filled after actual testing |
| Severity | Medium |
| Priority | Medium |
| Environment | Browser and operating system to be recorded during testing |
| Status | Sample — Not verified |
| Steps to Reproduce | 1. Open the website. 2. Enter a product name that should exist. 3. Click Search. |
| Expected Result | Relevant products or a clear no-results message should appear. |
| Actual Result | In this sample scenario, the results area remains blank and gives no feedback. |
| Attachment | Add screenshot or screen recording after reproducing. |

### BUG-102: Registration form accepts a password shorter than the stated minimum

| Bug Report Field | Details |
|---|---|
| Bug ID | BUG-102 |
| Title | Registration form accepts a password shorter than the stated minimum |
| Project | Sample Shopping Website B |
| Module | User Registration |
| Reported By | Student / Tester |
| Date | To be filled after actual testing |
| Severity | High |
| Priority | High |
| Environment | Browser and operating system to be recorded during testing |
| Status | Sample — Not verified |
| Steps to Reproduce | 1. Open the registration page. 2. Enter valid details. 3. Enter a password shorter than the displayed minimum. 4. Submit the form. |
| Expected Result | The form should reject the password and explain the minimum length. |
| Actual Result | In this sample scenario, the form accepts the short password. |
| Attachment | Add screenshot or screen recording after reproducing. |

### BUG-103: Cart quantity becomes zero after refreshing the page

| Bug Report Field | Details |
|---|---|
| Bug ID | BUG-103 |
| Title | Cart quantity becomes zero after refreshing the page |
| Project | Sample Store Website C |
| Module | Shopping Cart |
| Reported By | Student / Tester |
| Date | To be filled after actual testing |
| Severity | Medium |
| Priority | High |
| Environment | Browser and operating system to be recorded during testing |
| Status | Sample — Not verified |
| Steps to Reproduce | 1. Add one product to the cart. 2. Change its quantity to 2. 3. Refresh the page. |
| Expected Result | The selected quantity should remain 2, or the application should clearly explain that the cart is not saved. |
| Actual Result | In this sample scenario, the quantity changes to zero after refresh. |
| Attachment | Add screenshot or screen recording after reproducing. |
