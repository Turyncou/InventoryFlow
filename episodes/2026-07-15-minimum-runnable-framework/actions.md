# Actions

- Created `app/pom.xml` using Spring Boot `3.5.3` and Java 17 source
  compatibility.
- Added `app/mvnw.ps1` and `app/mvnw.cmd` to run Maven without a globally
  installed Maven.
- Added Aliyun Maven mirror configuration in the local runner because Maven
  Central timed out in this environment.
- Added tests for Spring context startup, health response, and package layout.
- Implemented `InventoryFlowApplication`, `HealthController`, `HealthResponse`,
  and domain package boundaries.
- Added design and implementation plan documents.
- Updated the requirement plan with real branches, acceptance criteria, and
  verification evidence.
- Updated `.gitignore` for local agent state, IDE files, Maven cache, and build
  output.
