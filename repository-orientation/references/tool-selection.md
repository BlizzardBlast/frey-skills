# Tool Selection and Output Integrity

Load this reference when tool choice or evidence fidelity could change the outcome. Follow the active workflow and repository instructions first. The reference grants no authority to execute, index, install, authenticate, or disclose data.

## Choose the smallest fitting tool

- Use native tools for ordinary local inspection or supported application controls, repository entry points and installed CLIs for reproducible commands, and MCP or a connector where it owns the state or offers a needed capability.
- Reuse functional evidence for the same operation and environment when it still applies. Treat installation, initialization, and tool discovery as availability signals. Verify the needed capability with a bounded, authorized operation and inspect its result. If a tool is absent, fails to initialize, or fails to provide the needed result, use a safe native or standard fallback and state any evidence gap.
- Use text search to locate candidates, structural search for syntax, and language-server or compiler queries for resolved types and references. Use a graph for cross-file paths when its index covers the relevant snapshot and files. For a stale index, fall back to source inspection. Verify material edges against the owning code.
- Identify the effective version from the runtime, lockfile, or toolchain. Prefer matching versioned documentation or local help. When only a different version is documented, identify the mismatch and verify material differences against the installed behavior or report the limit.
- Inspect repository-specific deterministic quality gates and their effects before running them. When behavior depends on a browser, device, or runtime, verify the intended target with an authorized, isolated operation and distinguish runtime evidence from static inspection.
- Check permissions, authentication, and external disclosure before using a connector or remote service. Keep private source, secrets, and logs local unless disclosure to that recipient is authorized. If corporate policy or a network restriction blocks access, prefer permitted local evidence and report the remaining gap.

## Preserve exact evidence

- Bound the query or capture before summarizing. Use compressed output to locate evidence when omitted detail is acceptable.
- Require unfiltered or demonstrably lossless output for compiler diagnostics, failed tests and assertions, machine-readable data, security findings, final verification and quality gates, and evidence used to justify review findings. Preserve the status and the diagnostic or structured payload needed for the claim. A successful exit code establishes process status. Verify output integrity separately.
- If exact evidence is missing, inspect the original output, use a documented bypass or recovery mechanism if available, or rerun the smallest authorized check with filtering disabled. Before relying on recovered or bypassed output, verify that it preserves the required evidence, such as complete assertions or exact structured values. Confirm recovered output belongs to the original operation and record a rerun as new evidence. A later filter's recovery can only restore what reached that filter. Record a verification gap if exact evidence remains unavailable. Keep sensitive evidence in an authorized location and disclose only what the task requires.
- Check the host's hook behavior before relying on filter order. Multiple command hooks may run concurrently on the same input.
