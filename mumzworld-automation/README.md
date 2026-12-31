\# Mumzworld QA Automation Assignment (Python)



\## Overview

Java automation background (POM, explicit waits, config separation, assertions) adapted into a pytest + Selenium structure for the Mumzworld UAE web flows (A1 Sign In, A2 Add to Cart).



\## Prerequisites \& Setup

1\. Python 3.15+ and Google Chrome.

2\. Create and activate virtual environment:

&#x20;  python -m venv .venv

&#x20;  .venv\\Scripts\\activate

&#x20;  pip install pytest selenium

3\. Set environment variables (do not commit credentials):

&#x20;  $env:MUMZWORLD\_EMAIL="your-test-account@example.com"

&#x20;  $env:MUMZWORLD\_PASSWORD="your-test-password"



\## How to Run

\- Smoke / shared logic tests:

&#x20; pytest -v web/tests/test\_smoke\_config.py

\- Web tests (A1 \& A2):

&#x20; pytest -v web/tests/test\_web\_sign\_in.py web/tests/test\_web\_add\_to\_cart.py



\## Cart Verification Choice

core/cart\_verifier.py asserts item title match, quantity, and cart badge count in one shared helper so web and mobile do not duplicate rules.



\## Known Limitations \& What Did Not Work

\- Web locators (A1 \& A2): Placeholder selectors in HomePage and ProductAndCartPage timed out on live Mumzworld (ACCOUNT\_BUTTON on /en and CART\_ITEM\_TITLE on /en/cart), though BasePage reports the URL, locator, and timeout clearly. With more time, I would inspect the live DOM selectors and add failure screenshots.

\- Mobile app (B1 \& B2): Not automated in this submission due to missing local Appium / emulator setup and time constraints.

