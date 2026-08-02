# Self-Learning

- Verification scripts that create named local resources must own cleanup in a
  `finally` path.
- Cleanup must target only the resource name created by the script and must not
  affect user-managed application containers.
