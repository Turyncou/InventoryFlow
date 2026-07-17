# Local k6 Load Testing Reference

This document localizes the external method used by TurInv-032 so project
agents can reuse it without depending on a runtime external link.

## Adopted Practices

- Use scenarios to model independent workloads and realistic traffic patterns.
- Use checks for response and business observations, then thresholds to turn
  failed checks into a non-zero test result.
- Keep smoke, load, and stress profiles distinct so a short confidence run is
  not confused with a saturation experiment.
- Use the official k6 Docker image when the host binary is not installed, and
  pass the script through standard input on Windows.

## Project Translation

InventoryFlow maps these practices to inventory reads, order creation, payment
confirmation plus duplicate replay, and cancellation. The script creates a
unique fixture per run and never relies on another project's data.

## Evidence Boundary

k6 results prove the selected local workload and thresholds. They do not prove
maximum production capacity, resilience to infrastructure faults, or a final
service-level objective without a documented environment and load profile.
