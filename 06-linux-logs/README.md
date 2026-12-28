# Lab 6: Separate a failure burst from a login

This is the short case for the section *Lab 6* of the book. The questions are given there. Read `collection-context.txt` first. Separate the failure burst from the expected login of the backup job. State what the Fail2ban entries establish and which records come from one producer.

## Submit

A short timeline that distinguishes failure, recorded action and successful authentication, and the next source to request.

## Provenance

The project authored these fictional exhibits for this lab. They adapt concepts from Threat-Hunting C01/C05, authentication and system log exercises, and the OS Audit Trails class. All record IDs, dates, paths, and events belong to this exercise. Use the supplied digests to verify the release before using evidence.

## Lab notes

The examples are text excerpts with explicit UTC where present. The journal example is an export excerpt rather than a native binary journal. You do not need to install Fail2ban or change firewall rules.

## Included evidence

- `app.log`
- `audit.log`
- `auth.log`
- `collection-context.txt`
- `cron.log`
- `fail2ban.log`
- `journal-export.txt`
- `syslog`

The directory `challenge/` holds the evidence for *Challenge 6*. It has its own README and manifest.
