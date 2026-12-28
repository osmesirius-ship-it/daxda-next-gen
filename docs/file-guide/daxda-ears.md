# File guide: daxda ears

Configuration and installation material for DAXDA Ears.

Descriptions come from each file's own title, docstring or comment where it has one, otherwise from its type or contents. They report what a file says about itself; no claim in them has been verified.

[Back to the repository guide](../REPOSITORY_GUIDE.md)

## daxda ears/DAXDA_Audio_Scribe_Starter

| File | Description |
|---|---|
| [CONFIGURATION.md](../../daxda%20ears/DAXDA_Audio_Scribe_Starter/CONFIGURATION.md) | Configuration contract |
| [INSTALL.md](../../daxda%20ears/DAXDA_Audio_Scribe_Starter/INSTALL.md) | Installation and permission steps |
| [Package.swift](../../daxda%20ears/DAXDA_Audio_Scribe_Starter/Package.swift) | swift-tools-version: 5.9 |
| [README.md](../../daxda%20ears/DAXDA_Audio_Scribe_Starter/README.md) | DAXDA Audio Scribe — macOS starter |
| [TEST_PLAN.md](../../daxda%20ears/DAXDA_Audio_Scribe_Starter/TEST_PLAN.md) | Acceptance test plan |

## daxda ears/DAXDA_Audio_Scribe_Starter/Sources/AudioScribeCLI

| File | Description |
|---|---|
| [main.swift](../../daxda%20ears/DAXDA_Audio_Scribe_Starter/Sources/AudioScribeCLI/main.swift) | SWIFT file |

## daxda ears/DAXDA_Audio_Scribe_Starter/Sources/AudioScribeCore

| File | Description |
|---|---|
| [RecordingState.swift](../../daxda%20ears/DAXDA_Audio_Scribe_Starter/Sources/AudioScribeCore/RecordingState.swift) | / Policy model for the app coordinator. Actual capture adapters must enforce this |
| [SessionSchedule.swift](../../daxda%20ears/DAXDA_Audio_Scribe_Starter/Sources/AudioScribeCore/SessionSchedule.swift) | / An explicitly defined recording window. Store dates as absolute instants; |

## daxda ears/DAXDA_Audio_Scribe_Starter/Sources/AudioScribeMacApp

| File | Description |
|---|---|
| [IMPLEMENTATION_NOTES.md](../../daxda%20ears/DAXDA_Audio_Scribe_Starter/Sources/AudioScribeMacApp/IMPLEMENTATION_NOTES.md) | Native adapter implementation notes |
| [Info.plist.template](../../daxda%20ears/DAXDA_Audio_Scribe_Starter/Sources/AudioScribeMacApp/Info.plist.template) |  |
