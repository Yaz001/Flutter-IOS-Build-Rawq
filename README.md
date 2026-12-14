# Flutter iOS Build — Rawq

GitHub Actions build tooling for a Rawq Flutter iOS application.

## What it does

The [build workflow](.github/workflows/build-rawq-ipa.yml) locates Flutter source, resolves packages, runs analysis and tests, compiles an unsigned iPhoneOS profile build, and packages an IPA with a SHA-256 checksum. Artifacts are retained for seven days.

## Required source

This repository currently contains the workflow only. Supply a complete Flutter project, including its native iOS project, through one of these supported locations:

- `mobile/`
- `rawq/mobile/`
- `rawq-source.zip` containing `mobile/` or `rawq/mobile/`

## Running a build

1. Upload the complete application source to a supported location.
2. Open **Actions → Build Rawq downloadable iOS IPA → Run workflow**.
3. Optionally provide an API URL ending in `/v1` through the `api_url` input.
4. Review the analysis, test and compilation steps.
5. Download `Rawq-iOS-unsigned-IPA` from a successful run.

Pushes to `main` affecting the supported source locations also trigger the workflow. It uses `macos-latest` and pins Flutter `3.47.9`; runner and SDK availability must be checked when building.

## Output and limitations

The IPA is unsigned and needs suitable signing and provisioning before installation on a normal iPhone. The backend runs separately. The workflow does not install the app or connect a phone. No successful build is asserted by this documentation.

[Developer profile](https://github.com/Yaz001)

