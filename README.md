# Evidence-First Digital Forensics — student artifacts

These exhibits accompany sixteen chapters of a digital-forensics textbook. Fifteen directories hold the evidence. Lab 16 starts at the root of the working copy and reuses the packages for Chapters 6 and 14. Challenge 16 combines six earlier challenges. Each directory has a provenance note and SHA-256 manifest. Verify a folder on Linux with `sha256sum -c SHA256SUMS.txt` or on macOS with `shasum -a 256 -c SHA256SUMS.txt`, run from that folder.

Read evidence from a working copy. Keep notes and derivatives outside the evidence directory. The core labs require a text or CSV viewer, `file`, `xxd`, a SHA-256 tool and The Sleuth Kit commands named in Chapter 2. The Windows logs in packages 7, 8 and 9 are `.evtx` files and are opened in Windows Event Viewer. Package 4 also uses ExifTool, binwalk and Python with Pillow. Packages 5, 11 and 13 use CyberChef, opened without a network connection. Package 8 uses `sqlite3` for a browser history. Packages 12 and 13 use Wireshark. The appendix *Preparing a Computer for the Laboratories* of the book lists the installation steps for Windows, macOS and Linux. Do not repeat a request from a capture. Do not run a decoded command or payload. Logs and associated records are classroom data. Treat all addresses as classroom data and keep the packet exercises offline.

| Chapter | Evidence folder |
| --- | --- |
| The Work of a Forensic Examiner | [01-hypothesis-and-custody](01-hypothesis-and-custody/) |
| Reading a Storage Volume | [02-evidence-image](02-evidence-image/) |
| Looking Inside a File | [03-disguised-files](03-disguised-files/) |
| Finding What a Picture Carries | [04-image-forensics](04-image-forensics/) |
| Undoing a Transformation | [05-encoding-and-cryptography](05-encoding-and-cryptography/) |
| What a Linux Host Remembers | [06-linux-logs](06-linux-logs/) |
| Following a Session in Windows | [07-windows-logs](07-windows-logs/) |
| Placing Many Records in One Order | [08-cross-source-timeline](08-cross-source-timeline/) |
| Defending the Finding | [09-capstone](09-capstone/) |
| Following a Request Through a Web Service | [10-web-application-logs](10-web-application-logs/) |
| Recognizing an Abnormal Payload | [11-abnormal-payloads](11-abnormal-payloads/) |
| Reading a Conversation on the Network | [12-network-evidence](12-network-evidence/) |
| Recognizing an Attack in Traffic | [13-attacks-in-traffic](13-attacks-in-traffic/) |
| Hunting Before the Alarm | [14-hypothesis-driven-hunt](14-hypothesis-driven-hunt/) |
| Examining an Account Written by AI | [15-ai-assisted-forensics](15-ai-assisted-forensics/) |
| The Investigator's Playbook | [06-linux-logs](06-linux-logs/) and [14-hypothesis-driven-hunt](14-hypothesis-driven-hunt/) |

## Answers

The [companion answer key](challenge-key/challenge-key.pdf) contains the challenge solutions, worked laboratories and discussion answers. Appendix D of the book contains the Knowledge Check answers. Open it after your own work.

## Two levels

The files at the top of each directory belong to the short laboratory of the chapter. The directory `challenge/` holds the larger collection for the section *Challenge* that follows it. Each `challenge/` has its own scope note, README and SHA-256 manifest, and it must be verified separately. Challenge 16 uses the collections of Challenges 6, 7, 8, 10, 12 and 14.

| Challenge | Collection |
| --- | --- |
| 1 | 1,823 scheduler lines, a receiver file and a custody ledger for fourteen exhibits |
| 2 | FAT16 image with three hundred receipts and a register of digests |
| 3 | 34 mail attachments |
| 4 | 39 pictures and the firmware of a camera |
| 5 | 181 unreadable values from eight hosts |
| 6 | One week of `auth.log`, `syslog` and `fail2ban.log` from a gateway |
| 7 | Security and Sysmon exports of one desktop |
| 8 | 49 transfers over two hosts and two receivers |
| 9 | E01 image of the fictional case Project Blue Lantern |
| 10 | 26,172 web requests with origin and application logs |
| 11 | 10,098 web requests with application, process, login and connection records |
| 12 | Capture of 10,000 frames |
| 13 | Capture of 66,329 frames with the state table of a server |
| 14 | Three days of host logs and the scheduled jobs of six servers |
| 15 | 1,917 events and eighteen claims |

Most lab evidence is synthetic. Lab 4 includes a reference photograph with edited metadata. Lab 7 includes an anonymized copy of a Windows log recorded on a classroom computer. Some challenges use anonymized background records of working systems. The attack scenarios are purely fictional and were created as synthetic data for training purposes only. The provenance note in each directory states the source. Addresses in 10.0.0.0/8 and 198.18.0.0/15 are replacements in these collections.

## Licence

Copyright 2026 Chinnapong Angsuchotmetee. Except where noted otherwise, the material in this repository is licensed under [Creative Commons Attribution 4.0 International](LICENSE) (CC BY 4.0). It may be shared and adapted, also commercially, if the author is credited, the licence is linked and changes are indicated. The licence covers only material for which the author holds the rights.

Suggested credit: *Chinnapong Angsuchotmetee, Evidence-First Digital Forensics, student artifacts, <https://github.com/chinnapong/forensiclab>, CC BY 4.0.*

The three reference photographs inside the disk image of Challenge 9 are by other authors and keep their own licences, CC BY-SA 3.0 and CC0. Their titles, authors and sources are listed in the [README of Challenge 9](09-capstone/challenge/README.md). The textbook itself is not part of this repository and is not covered by this licence.
