# Digital Forensics, Evidence First — student artifacts

These synthetic exhibits accompany twelve chapters of a digital-forensics textbook. Eleven directories hold the evidence. Chapter 12 reuses the packages for Chapters 4 and 10. Each directory has a provenance note and SHA-256 manifest. Verify a folder on Linux with `sha256sum -c SHA256SUMS.txt` or on macOS with `shasum -a 256 -c SHA256SUMS.txt`, run from that folder.

Read evidence from a working copy. Keep notes and derivatives outside the evidence directory. The core labs require only a text or CSV viewer, `file`, `xxd`, a SHA-256 tool and The Sleuth Kit commands named in Chapter 2. Event Viewer is useful for finding the corresponding live Windows channels and optional for the provided CSV fixtures. Logs and associated records are classroom data. The exercise network addresses are documentation addresses.

| Chapter | Evidence folder |
| --- | --- |
| The Work of a Forensic Examiner | [01-hypothesis-and-custody](01-hypothesis-and-custody/) |
| Reading a Storage Volume | [02-evidence-image](02-evidence-image/) |
| Looking Inside a File | [03-disguised-files](03-disguised-files/) |
| What a Linux Host Remembers | [04-linux-logs](04-linux-logs/) |
| Following a Session in Windows | [05-windows-logs](05-windows-logs/) |
| Placing Many Records in One Order | [06-cross-source-timeline](06-cross-source-timeline/) |
| Defending the Finding | [07-capstone](07-capstone/) |
| Following a Request Through a Web Service | [08-web-application-logs](08-web-application-logs/) |
| Reading a Conversation on the Network | [09-network-evidence](09-network-evidence/) |
| Hunting Before the Alarm | [10-hypothesis-driven-hunt](10-hypothesis-driven-hunt/) |
| Examining an Account Written by AI | [11-ai-assisted-forensics](11-ai-assisted-forensics/) |
| The Investigator's Playbook | [04-linux-logs](04-linux-logs/) and [10-hypothesis-driven-hunt](10-hypothesis-driven-hunt/) |
