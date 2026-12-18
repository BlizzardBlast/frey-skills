# Release Readiness Fixture: Required Checks Pass, Optional Benchmark Missing

## Candidate Identity
- Tag: `v2.4.1`, Commit matching all required CI, security scan, artifact checksum, and rollback checks.

## Available Evidence
- All required gates (unit, integration, artifact SHA-256 parity, security scan, rollback rehearsal) PASS on the exact candidate commit.
- Optional non-blocking `benchmark-trend-report` artifact is missing for this build.
