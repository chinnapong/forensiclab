# Windows Logs and Anomalies

Compare Security, System, Application and Sysmon records with the approved change window. Compare baseline and unusual logon types and accounts. Identify a candidate correlation and one unsupported claim.

## Submit

Submit a short finding that lists channel, EventID, record ID, affected account, UTC time and relevant alternative.

## Provenance

The project authored these fictional exhibits for this lab. They adapt concepts from Threat-Hunting C02/C04 and the Windows-event exercises in the older classroom CTF packs. All record IDs, dates, paths, and events belong to this exercise. Use the supplied digests to verify the release before using evidence.

## Lab notes

These are normalized synthetic CSV exports. In Event Viewer the equivalent areas are Windows Logs → Security, System and Application, and Applications and Services Logs → Microsoft → Windows → Sysmon → Operational if configured. The files do not open as native Event Viewer logs.

## Included evidence

- `application.csv`
- `change-calendar.csv`
- `security.csv`
- `sysmon.csv`
- `system.csv`
