# Offload extension index

This repository publishes a signed catalog for the [Offload](https://github.com/AgentKosticka/Offload) CLI. Each record is a catalog-reviewed release and includes the extension's GitHub repository. Offload uses the signed catalog version as **latest verified** and reads the repository's signed GitHub releases to show **latest**. A newer repository release is visible immediately, but remains marked as not catalog reviewed. Installing a catalog version verifies its digest and publisher signature; choosing `NAME@latest` additionally checks the release signature against the publisher key trusted by the catalog. The catalog is free to mirror without running a registry service.

## Current packages

Upgrade the CLI and worker to Offload 1.0.0-beta.5 or later before installing these releases.

| Package | Version | Features |
| --- | --- | --- |
| [FRC](https://github.com/AgentKosticka/offload-frc) | 1.0.0-beta.7 | WPILib C++ builds for roboRIO and SystemCore, Gradle cache exchange, GoogleTest and Catch2 |
| [CMake](https://github.com/AgentKosticka/offload-cmake) | 1.0.0-beta.3 | Ninja builds, CTest and cross-host ccache reuse |

Run `offload extension install frc` or `offload extension install cmake` and review the requested permissions.

## Submit an extension

Run `offload extension publish --submit` from a clean public GitHub repository after pushing your changes. The CLI creates a signed release and opens a catalog pull request. Maintainers review and sign the catalog separately.

## Manual submission

1. Read the [author guide](https://github.com/AgentKosticka/Offload/blob/main/docs/extensions.md). Publish source, versioned packages, permissions, a license and install instructions. Sign the package with your publisher key.
2. Append a record to `index.json` in a pull request. Keep existing versions and use a unique lowercase short name matching the last section of your manifest ID. Set `Repository` to the public `OWNER/REPOSITORY` that publishes the extension and use its HTTPS versioned release URL. Include a link demonstrating publisher ownership.
3. Run `python3 validate.py`. The checks verify metadata and signature syntax without executing submissions. Do not edit the index signature.
4. Maintainers check ownership, image provenance, requested capabilities, source and package integrity. Verify the submitted package offline against the supplied public key before approving. Prepare an updated detached signature in a trusted checkout and merge the reviewed index and signature together.

## Maintainers

Store the catalog private key outside this checkout. Run `offload extension sign /private/path/index.key index.json` and `python3 validate.py --verify`. Include the resulting `index.json.sig` in the reviewed commit. Never sign from a pull request workflow. Key rotation requires a client trust update. The index authenticates packages, not their suitability for your workloads.

The beta uses a manually reviewed catalog. Independent installs via `github:owner/repository` or direct URLs do not require a listing.
