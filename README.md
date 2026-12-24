# Digital Forensics, Evidence First — student artifacts

These synthetic exhibits accompany eight chapters of a digital-forensics textbook. Each chapter folder contains a worksheet, a provenance note and a SHA-256 manifest. Verify a folder on Linux with `sha256sum -c SHA256SUMS.txt` or on macOS with `shasum -a 256 -c SHA256SUMS.txt`, run from that folder.

Read evidence from a working copy. Keep notes and derivatives outside the evidence directory. The core labs require only a text or CSV viewer, `file`, `xxd`, a SHA-256 tool and The Sleuth Kit commands named in Chapter 2. Event Viewer is useful for finding the corresponding live Windows channels and optional for the provided CSV fixtures. Logs and associated records are classroom data. The exercise network addresses are documentation addresses.

| Chapter | Evidence folder |
| --- | --- |
| An Investigable Question | [01-hypothesis-and-custody](01-hypothesis-and-custody/) |
| An Evidence Copy You Can Examine | [02-evidence-image](02-evidence-image/) |
| When a File Looks Like Something Else | [03-disguised-files](03-disguised-files/) |
| Linux Logs and Fail2ban | [04-linux-logs](04-linux-logs/) |
| Windows Logs and Anomalies | [05-windows-logs](05-windows-logs/) |
| Correlating Records Across Systems | [06-cross-source-timeline](06-cross-source-timeline/) |
| Defend the Finding | [07-capstone](07-capstone/) |
| AI-Assisted Forensics | [08-ai-assisted-forensics](08-ai-assisted-forensics/) |
