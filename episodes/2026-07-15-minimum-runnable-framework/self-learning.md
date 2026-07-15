# Self-Learning

Decision: `solidify`.

Signals:

- The release branch did not contain the harness documents available on the
  prior work branch. Future feature starts from release branches may have less
  harness context than the current development branch.
- Local Maven was not installed, so Java features need a repository-local build
  runner or wrapper.
- Maven Central timed out from this environment, requiring a local mirror
  setting for repeatable verification.

Capabilities to solidify later:

- The requirement start script should avoid writing literal PowerShell variable
  placeholders into generated requirement plan files.
- Java project verification should support `app/mvnw.cmd` when Maven is absent.
- Release branch preparation should include required harness context before
  product feature branches start.
