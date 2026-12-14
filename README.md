# Rawq · Flutter iOS Build Pipeline

**Personal build engineering project by Yazan Al Hasani**

A GitHub Actions pipeline that takes a complete Flutter project through static analysis, tests, iPhoneOS compilation and downloadable unsigned IPA packaging.

> **بالعربي:** هذا مشروع شخصي لأتمتة بناء تطبيق Flutter على iOS. يوضّح خطوات فحص الكود واختباره وتجميعه وتجهيز ملف IPA. كود تطبيق Rawq وواجهاته غير مرفقين في هذا المستودع.

![Rawq pipeline: source discovery, quality checks, iOS compilation, packaging and downloadable artifacts](docs/images/build-pipeline.png)

## Project at a glance

| Area | Implementation |
|---|---|
| Runner | GitHub-hosted `macos-latest` |
| SDK configuration | Flutter `3.47.9`, stable channel |
| Quality gates | Dependency resolution, static analysis and Flutter tests |
| Build target | iPhoneOS profile, ahead-of-time compiled, unsigned |
| Integrity checks | Mach-O binary check, archive validation and SHA-256 checksum |
| Delivery | Actions artifacts retained for seven days |
| Current scope | Workflow tooling; application source must be supplied separately |

The images describe the actual workflow configuration. They are engineering diagrams, rather than application screenshots or evidence of a successful build. An iOS build has not been verified from this source-only workflow repository.

## Why this project exists

Creating an IPA involves more than archiving a Flutter folder. The native iOS project, dependencies, test results, compiled application and package structure all need to line up. This pipeline makes those stages explicit and stops when a required check fails.

The build configuration is kept in [one reviewable workflow](.github/workflows/build-rawq-ipa.yml). Its source-discovery logic, validation steps and artifact outputs can be inspected without needing private application code or signing credentials.

## How it works

1. **Find the source.** Locate a complete Flutter project and verify `ios/Runner.xcodeproj` is present. An optional source ZIP is checked for paths escaping its extraction directory before extraction.
2. **Resolve and check.** Run `flutter pub get`, `flutter analyze` and `flutter test`. These steps must succeed before compilation.
3. **Compile.** Run `flutter build ios --profile --no-codesign` on macOS. An optional `API_BASE_URL` compile-time value is passed through when supplied.
4. **Validate and package.** Verify the compiled `Runner` binary is Mach-O, place `Runner.app` under `Payload/`, create an IPA, and test its ZIP structure.
5. **Publish artifacts.** Upload the unsigned IPA, SHA-256 checksum and installation notes. A separate failure-artifact step attempts to retain available build diagnostics.

## Source input

The workflow checks these locations in this order:

| Priority | Flutter project location |
|---|---|
| 1 | `mobile/` |
| 2 | `rawq/mobile/` |
| 3 | `rawq-source.zip` → `rawq/mobile/` |
| 4 | `rawq-source.zip` → `mobile/` |

Each project needs a `pubspec.yaml` and its complete native iOS project. The source ZIP is extracted to `_rawq_source/`. An invalid ZIP extraction path causes the workflow to stop.

Keep signing keys, provisioning profiles, production credentials and private data out of a public source upload. The optional API URL is configuration, and is not a secure channel for credentials.

## Run the workflow

1. Supply the complete application source in one of the supported locations above.
2. Open **Actions → Build Rawq downloadable iOS IPA → Run workflow**.
3. Optionally enter the backend base URL through `api_url`; its documented format ends in `/v1`. The workflow passes it through and does not validate that format or backend reachability.
4. Review the source, analysis, test, compilation and packaging logs.
5. After a successful run, download **Rawq-iOS-unsigned-IPA** from that run's **Artifacts** section.

Pushes to `main` that change `mobile/**`, `rawq/mobile/**` or `rawq-source.zip` also trigger a build. Newer runs for the same Git ref cancel earlier runs. The build job has a 30-minute timeout.

Flutter version and macOS runner availability should be checked before building. No signing account or backend is provisioned by this workflow.

## What you receive

![Output structure: Actions artifact containing the IPA package, SHA-256 checksum and signing notes](docs/images/artifact-layout.png)

| File | Purpose |
|---|---|
| `Rawq-iOS-unsigned.ipa` | Unsigned iPhoneOS profile application package |
| `SHA256SUMS.txt` | SHA-256 checksum produced for the IPA |
| `README.txt` | Notes about signing, installation and the separate backend |

When a run fails, the workflow attempts to upload available `Podfile.lock` and `build/ios/logs/**` files under **Rawq-iOS-build-diagnostics**. Diagnostics may be absent if failure occurs before those files exist. All uploaded artifacts expire after seven days.

**Installation boundary:** an unsigned IPA needs suitable signing and provisioning before installation on a normal iPhone. This pipeline does not install the app, publish to TestFlight or App Store, or connect a phone.

## Repository layout

```text
.github/workflows/build-rawq-ipa.yml   Build automation
docs/diagrams/                       Editable Graphviz diagram sources
docs/images/                         Diagrams rendered from those sources
README.md                            Project overview and operating guide
```

To regenerate the diagrams with Graphviz:

```sh
dot -Tpng docs/diagrams/build-pipeline.dot -o docs/images/build-pipeline.png
dot -Tsvg docs/diagrams/build-pipeline.dot -o docs/images/build-pipeline.svg
dot -Tpng docs/diagrams/artifact-layout.dot -o docs/images/artifact-layout.png
```

## Author

**Yazan Al Hasani** · Independent personal project
[GitHub](https://github.com/Yaz001) · [Email](mailto:yazanalhasani998@gmail.com)
