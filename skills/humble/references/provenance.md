# Provenance

[manifest.json](../manifest.json) records upstream URL, pinned commit, original path, installed path and SHA-256 for every vendored file. Matt Pocock, Lauren Tan (pstack) and Jesse Vincent (Superpowers) retain their original MIT notices in the vendor trees. Files were copied from git blobs at the pinned commits, avoiding checkout newline transformations. Only SKILL.md filenames became ORIGINAL.md; file contents are byte-identical.

The user's computer-use-no-limit is a local snapshot, including its full instructional tree. No separate license was present; it remains private user material. UI metadata and its icon were excluded because Humble supplies the sole discoverable entry point. External runtime packages and the elevated helper are not copied.

Run `python scripts/verify-vendor.py` from the checkout to verify hashes, inventory, router/overlay links, sole skill discovery and role TOML syntax. Run with `--upstream-root <directory>` to additionally compare each public source file to git blobs in child clones named matt, pstack and superpowers at the recorded commits. For personal bytes, `--personal-source <skill-directory>` compares against the original local snapshot.

Future customization belongs in a clearly named overlay first. Updating originals requires an intentional repin and regenerated manifest; editing a vendor file without updating its recorded source breaks provenance verification. Hash equality alone checks integrity against the manifest, not trust in its author.
