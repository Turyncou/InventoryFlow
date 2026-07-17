# Verification

- `.\mvnw.cmd test` from `app`: exit 0, 23 tests passed.
- `harness/hooks/java-syntax-style-agent.ps1 -Compile`: exit 0.
- `git diff --check`: exit 0.
- `run-server-load-test.ps1 -Profile smoke -BaseUrl http://host.docker.internal:18080`: exit 0, 61 checks passed, p95 14.69 ms.
- `run-server-load-test.ps1 -Profile load -BaseUrl http://host.docker.internal:18080`: exit 0, 3817 checks passed, p95 4.13 ms.
- `run-server-load-test.ps1 -Profile stress -BaseUrl http://host.docker.internal:18080`: exit 0, 13393 checks passed, p95 3.24 ms.
- All profiles reported 0% HTTP failures and 0% workflow errors. The stress profile observed 41 VUs, below its configured 43-VU local ceiling.
- UI acceptance was not applicable because this feature changes test tooling only.
