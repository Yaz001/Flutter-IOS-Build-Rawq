# رَوْق · Rawq

**Chalet management, thoughtfully arranged.**
A personal product experience by **Yazan Al Hasani**.

![Rawq product presentation: property management, booking calendar and monthly reports](docs/images/rawq-product-showcase.png)

## الفكرة

روق يجمع إدارة الشاليهات والحجوزات والمصاريف والتقارير في مساحة عربية هادئة.
بدل التنقل بين جداول منفصلة، تظهر المواعيد والشاليهات والأرقام ضمن تجربة واحدة،
بتدرجات أخضر وعاجي، وتسلسل واضح للمعلومات، واتجاه عربي كامل.

This repository brings together a redesigned product presentation, an interactive
browser showcase, and separate Flutter iOS build tooling. The presentation is
based on the app views provided by its author. The original Flutter application's
source is not bundled here.

## Explore the experience

| View | What it communicates |
|---|---|
| Overview | Upcoming stays, properties, earned revenue and operating surplus |
| Booking calendar | A month view, property filter and selected-day details |
| Properties | Chalet cards, weekday/weekend sample rates and booking entry |
| Expenses | A property-linked ledger that feeds the monthly summary |
| Reports | Earned revenue, future bookings, expenses, per-property totals and CSV export |
| Notifications | A quiet, contextual place for short updates |

### A presentation, rather than a raw screen capture

The cover is an art-directed product visualization inspired by the supplied app
views. It removes recording indicators, operating-system chrome and test guest
labels, and brings the product's interface language into a coherent presentation.
The property imagery is illustrative and does not represent an identified live
listing. Values and dates shown in the interactive showcase are fictional.

### Interactive browser showcase

The [showcase source](showcase/) rebuilds the key interface as a responsive Arabic
browser experience. It includes functioning navigation, month switching,
property/day filters, booking detail dialogs, local demonstration booking and
expense entry, overlap validation, derived summaries, CSV export and a reset
control. Phone layouts use bottom navigation; wider layouts use a sidebar.

The initial demonstration is anchored to **9 November 2026**. Earned revenue is
counted by checkout month for stays completed by that demonstration date. Future
bookings appear separately. Expenses belong to their recorded month.

```sh
python3 -m http.server 8088
```

Open `http://localhost:8088/showcase/`. Changes stay in this browser under a
separate demonstration storage key. The showcase does not submit real bookings,
process payments or connect to a live backend. It is a presentation implementation,
not the original Flutter application or a verified mobile release.

## Source layout

```text
showcase/                             Interactive Arabic product presentation
showcase/assets/chalet-illustration.png   Original illustrative property image
docs/images/rawq-product-showcase.png Product presentation board
.github/workflows/build-rawq-ipa.yml   Separate iOS build tooling
docs/diagrams/                       Editable build diagrams
```

## Flutter iOS build tooling

The build workflow is kept as a separate engineering part of this project.
It needs the complete Flutter source before it can compile an iOS application.

![Rawq workflow from source discovery to unsigned IPA](docs/images/build-pipeline.png)

## Project at a glance

| Area | Implementation |
|---|---|
| Runner | GitHub-hosted `macos-latest` |
| SDK configuration | Flutter `3.47.9`, stable channel |
| Quality gates | Dependency resolution, static analysis and Flutter tests |
| Build target | iPhoneOS profile, ahead-of-time compiled, unsigned |
| Integrity checks | Mach-O binary check, archive validation and SHA-256 checksum |
| Delivery | Actions artifacts retained for seven days |
| iOS source requirement | Complete Flutter application source must be supplied separately |

The build diagrams describe the workflow configuration. A successful iOS build has not been verified from this repository without the original application source.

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

## Build diagram sources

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
