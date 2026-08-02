# Verification

- Java test suite: 35 passed.
- Java syntax/style and compile gate: passed.
- Traffic Compose configuration: passed.
- Healthy traffic profile: 49 successful checks, 0% HTTP failures.
- Weighted distribution: `backend-a=31`, `backend-b=9` over 40 paced requests.
- Failure exclusion: 12/12 requests reached `backend-a` while `backend-b` was stopped.
- Recovery: weighted distribution returned after `backend-b` was restarted.
- Overload: 43 responses were `200`, 17 were bounded `503` admission responses.
