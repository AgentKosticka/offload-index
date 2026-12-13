# Offload extension index

This repository publishes a signed, static catalog for the [Offload](https://github.com/AgentKosticka/Offload) CLI. Users can run `offload extension search` and `offload extension install NAME`. The client verifies the index against its embedded Ed25519 public key, then verifies each archive against its SHA-256 digest and publisher signature. The catalog is free to mirror without running a registry service.

## Submit an extension

Run `offload extension publish --submit` from a clean public GitHub repository after pushing your changes. The CLI creates a signed release and opens a catalog pull request. Maintainers review and sign the catalog separately.

## Manual submission

1. Read the [author guide](https://github.com/AgentKosticka/Offload/blob/main/docs/extensions.md). Publish source, versioned packages, permissions, a license and install instructions. Sign the package with your publisher key.
2. Append a record to `index.json` in a pull request. Keep existing versions and use a unique lowercase short name matching the last section of your manifest ID. Use HTTPS release URLs. Include a link demonstrating publisher ownership.
3. Run `python3 validate.py`. The checks verify metadata and signature syntax without executing submissions. Do not edit the index signature.
4. Maintainers check ownership, image provenance, requested capabilities, source and package integrity. Verify the submitted package offline against the supplied public key before approving. Prepare an updated detached signature in a trusted checkout and merge the reviewed index and signature together.

## Maintainers

Store the catalog private key outside this checkout. Run `offload extension sign /private/path/index.key index.json` and `python3 validate.py --verify`. Include the resulting `index.json.sig` in the reviewed commit. Never sign from a pull request workflow. Key rotation requires a client trust update. The index authenticates packages, not their suitability for your workloads.

The beta uses a manually reviewed catalog. Independent installs via `github:owner/repository` or direct URLs do not require a listing.
