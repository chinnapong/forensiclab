# Lab 7: Compare expected and unusual activity

This is the short case for the section *Lab 7* of the book. The questions are given there. Build the reference from `change-calendar.csv`. Compare the later session with it and compare Security with Sysmon.

## Submit

A comparison table with a locator for every claim, and one finding for each sequence.

## Open the logs

The `.evtx` files are in the Windows event log format. Work on a copy. In Windows Event Viewer choose **Action, Open Saved Log**, select the file and accept the proposed name. The log appears under **Saved Logs**. The Details tab with **XML View** shows every field, and it shows the time in UTC. The chapter explains each step with pictures.

On another system, `evtxexport` from the libevtx package prints the same fields as text.

Event Viewer takes the message text from the programs that are installed on the examiner's computer. If Sysmon or Classroom Inventory is not installed, the General tab says that the description cannot be found. The recorded values are still complete in the Details tab.

## Provenance

Network Level Authentication for remote desktop was switched off on LABWIN. A failed remote logon therefore has type 10. With this setting on, it would commonly have type 3.

`recorded-security.evtx` was written and saved by Windows 11 on a classroom machine of the author on 6 October 2025. The user name, computer name, machine identifier and one encoded text were replaced by values of the same length. Unused space that held remains of older events was filled with zeros, and the checksums were calculated again. It is therefore an anonymized copy and not the original file.

`security.evtx`, `system.evtx`, `application.evtx` and `sysmon.evtx` were built for this lab in the same format. They were not recorded by a running Windows computer. Their host, people, times and programs are fictional. A Sysmon field that the lab does not use holds a hyphen.

## Included evidence

- `application.evtx`
- `change-calendar.csv`
- `recorded-security.evtx`
- `security.evtx`
- `sysmon.evtx`
- `system.evtx`

The directory `challenge/` holds the evidence for *Challenge 7*. It has its own README and manifest.
