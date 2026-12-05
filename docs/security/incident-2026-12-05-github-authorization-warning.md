# Security Incident Report: GitHub Authorization Warning

**Incident date:** 2026-12-05  
**Repository:** `0xsoldeus/pqc-for-learners`  
**Affected surface:** GitHub repository write authorization and potential GitHub Actions execution  
**Status:** Authorization denied; no confirmed execution or endpoint compromise  
**Classification:** Suspicious executable-content write; potential CI/supply-chain exposure. Malicious intent is unconfirmed.

## Executive summary

During an attempted repository-maintenance operation, GitHub displayed an authorization dialog asking whether ChatGPT could create a repository blob containing a Bash script that downloads and extracts a GitHub repository tarball. GitHub's dialog displayed a **“Suspicious Instruction”** warning and explained that the blob contained executable behavior rather than merely opaque content.

The repository owner denied the request. The GitHub connector then reported that the user had declined the approval-required operation. No successful commit or branch-ref update was returned for that attempted batch.

This is a real security-relevant event, but the available evidence does **not** establish that malware was installed on the owner's computer or that a deliberate attack against the local machine was carried out. The most directly supported concern is the introduction of an executable bootstrap/download-and-extract script into a repository, with possible execution on a CI runner if a workflow invoked it.

## What was observed

The user-provided screenshot showed the following GitHub authorization description:

> Creates a repository blob containing a Bash script that downloads and extracts a GitHub repository tarball; the blob content includes executable commands but no sensitive personal data.

The warning panel was titled **“Suspicious Instruction”** and stated that the repository blob contained a script that downloads and extracts repository contents, which is executable behavior unrelated to merely storing opaque content.

The attempted maintenance batch discussed in the project conversation included CI-script path handling, adding the LWE helper-export test to the native test command, updating the ML-KEM notebook's malformed-ciphertext lesson, and adding the related test to the lint job. The exact contents and hash of the script described in the authorization dialog are not preserved in the available incident evidence.

## Security interpretation

### What kind of risk does this represent?

The supported classification is **potential CI supply-chain exposure / unsafe CI bootstrap behavior**:

1. A repository write would store executable Bash content in the project.
2. If a workflow or a person later executed that script, it would run with that execution environment's permissions.
3. The described behavior included downloading and extracting a repository tarball. Depending on the exact script, extraction destination, archive source, validation, and subsequent commands, this could create code-integrity or runner-security risks.
4. If executed inside GitHub Actions, the relevant first-order environment would be the hosted or self-hosted Actions runner—not automatically the repository owner's personal computer.

A malicious script running in CI could potentially access files, tokens, or secrets made available to that job, subject to the workflow's permissions and runner configuration. **There is no evidence in the available record that this script accessed, copied, or exfiltrated any secret.**

### Was this an attack on the owner's personal computer?

**That is not established by the screenshot.** The dialog described creation of a repository blob. Creating a Git blob stores content; it does not, by itself, execute the script on a local computer. The screenshot does not show a local process, local download, local extraction, persistence mechanism, credential theft, or malware execution.

The more accurate description is: **an attempted repository change containing executable download-and-extract behavior that GitHub flagged as suspicious, with potential downstream CI-runner exposure if executed.** It would be inaccurate to label this a confirmed compromise or a proven malware attack on the owner's PC.

## Timeline and disposition

- **2026-12-05:** A GitHub authorization dialog appeared for a repository blob containing the described Bash download-and-extract script.
- **2026-12-05:** The repository owner denied the authorization request.
- **After denial:** The GitHub connector returned an approval/login-required error stating that the user had declined the operation.
- **At the time this report was prepared:** The latest observed `main` commit before this incident report was `f0e4a606f6fbb3e5ac1c9875af81072d428036ae52e4a13879b3d66a0192926c`.
- No successful commit or branch-ref update was returned for the rejected batch. This does not prove that no intermediate, uncommitted Git object was ever created; the available result did not provide enough evidence to make that claim.

## Evidence limits

The following items are not available in the incident record:

- The complete Bash script body and its blob SHA.
- A forensic copy of the exact authorization payload beyond the user-provided screenshot.
- Evidence that the script was invoked by GitHub Actions or run locally.
- Process, network, filesystem, or audit logs showing execution.
- Evidence of secret access, credential exfiltration, persistence, or endpoint compromise.
- Evidence establishing malicious intent rather than an unsafe or poorly scoped CI-bootstrap implementation.

The GitHub warning is a meaningful security signal, not a malware verdict. The exact script must be recovered and reviewed before making a stronger attribution.

## Containment and recommended follow-up

### Actions already taken

- The authorization request was denied.
- The rejected batch was not confirmed as committed or pushed.
- No local shell command or clipboard payload was run as part of the reported event.
- Further repository writes should remain paused until the exact proposed diff and executable content have been reviewed.

### Checks before any future CI change

1. Recover and inspect the exact script and its Git blob, if it exists. Review every command, download URL, archive name, extraction path, and command executed after extraction.
2. Inspect the workflow files to determine whether the script is invoked, under which event triggers, and with what token and secret permissions.
3. Verify the archive source and integrity before extraction. Prefer a pinned, reviewed source and a cryptographic digest or immutable commit reference.
4. Keep workflow token permissions to the minimum required. Do not expose deployment or personal credentials to untrusted build steps.
5. Avoid executing downloaded repository contents merely because an archive was successfully fetched and extracted.
6. Preserve the screenshot, relevant connector error, workflow logs, and any recovered blob SHA as incident evidence.

Do not run the unreviewed script locally or in CI as a diagnostic step.

## Final assessment

**Confirmed:** GitHub warned that an attempted repository blob contained executable Bash behavior to download and extract repository contents; the owner denied the authorization request.

**Plausible risk:** If such a script were later executed by CI, it could expose the runner and any credentials available to that job to whatever the script actually does.

**Not confirmed:** A malware payload, a deliberate attack against the owner's personal computer, local execution, secret theft, persistence, or machine compromise.

This report intentionally distinguishes observed facts from possible impact. It should be revised only when the exact script, blob, workflow invocation, or execution evidence becomes available.
