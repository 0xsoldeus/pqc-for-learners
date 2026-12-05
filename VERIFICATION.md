# Native PQC environment verification

This file records the exact liboqs mechanism identifiers discovered by the
native environment report. CI regenerates it from the installed native library.

- liboqs version: `0.16.0`
- liboqs-python version: `0.16.0`

Matching is case-insensitive and normalizes underscores to hyphens. The
provider-returned identifiers are kept unchanged. The gate requires a non-empty
match for each of the following families:

- `ml-kem-768`
- `ml-dsa-65`
- `slh-dsa`

## Exact names observed in the earlier native inventory

The earlier liboqs 0.16.0 inventory returned these ML-KEM and ML-DSA identifiers:

- `ML-KEM-768`
- `ML-DSA-65`

It also returned 156 SLH-DSA identifiers. CI resolves and writes all
of their exact names to this file at runtime; the full list is intentionally
not duplicated in this source-controlled reference.
