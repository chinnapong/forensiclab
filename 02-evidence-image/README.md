# Lab 2: Make a reproducible derivative

This is the short case for the section *Lab 2* of the book. The questions are given there. Record size, file system and sector range of D01. Compare the allocated entry with the deleted entry, extract the allocated entry and record how it was derived.

## Submit

The examination worksheet and the derivative record.

## Provenance

The project authored these fictional exhibits for this lab. They adapt concepts from a small analogue of Quiet Drop deleted-file examination and Blue Lantern image version control. All record IDs, dates, paths, and events belong to this exercise. Use the supplied digests to verify the release before using evidence.

## Lab notes

The fixture is a flat FAT12 volume starting at byte zero. It has no partition table. Use `fsstat evidence-fat12.img` and `fls -r evidence-fat12.img`. Extract an allocated file using `icat evidence-fat12.img ADDRESS` to a separate working directory. Keep the lab image read-only.

## Included evidence

- `acquisition-note.txt`
- `evidence-fat12.img`

The directory `challenge/` holds the evidence for *Challenge 2*. It has its own README and manifest.
