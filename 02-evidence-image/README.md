# An Evidence Copy You Can Examine

Verify the release digest, inspect the FAT filesystem, and distinguish allocated and deleted entries. Determine whether the images described as a partition image and as a whole disk require different offset assumptions.

## Submit

Submit the filesystem type, a file metadata address, a derived copy digest, and one limit of deleted-file recovery.

## Provenance

The project authored these fictional exhibits for this lab. They adapt concepts from A small analogue of Quiet Drop deleted-file examination and Blue Lantern image version control. All record IDs, dates, paths, and events belong to this exercise. Use the supplied digests to verify the release before using evidence.

## Lab notes

The fixture is a flat FAT12 volume starting at byte zero. It has no partition table. Use `fsstat evidence-fat12.img` and `fls -r evidence-fat12.img`. Extract an allocated file using `icat evidence-fat12.img ADDRESS` to a separate working directory. Keep the lab image read-only.

## Included evidence

- `acquisition-note.txt`
- `evidence-fat12.img`
