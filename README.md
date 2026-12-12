# UnlimitedBD Restore Verification Engine

Created and owned by Shoukhin.

Verify actual restored directory contents against a trusted expected SHA-256 and byte-count manifest, detecting missing, extra, corrupt and nonregular objects.

## Quick start

Python 3.10 or newer; standard library only. Use a dedicated trusted local workspace. No installation into a live service is required.

Use --directory RESTORED_DIRECTORY to check actual restored files against an independently trusted expected manifest. The directory must be stable during verification.

```sh
python tool.py example.json
```

## Tests

```sh
python -m unittest -v
```

## AI and automation integration

Input: Trusted manifest of portable relative paths, byte lengths and digests; explicitly selected restored directory.

Output: Per-file verification outcomes and completeness gate.

Limitations: Read-only file verification; not a backup or restore executor, no application consistency proof or authenticity without an independently trusted manifest. No symlinks, up to 1000 files, 64 GiB total.

Use only authorized data and systems. Do not publish local inventories, credentials or configuration. This is a scoped v0.1 community implementation, not a certification of the original private deployment.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#Backup #Restore #DisasterRecovery #Integrity #Sha256 #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
