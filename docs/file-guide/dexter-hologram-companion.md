# File guide: DEXTER_HOLOGRAM_COMPANION

Holographic companion server and interface.

Descriptions come from each file's own title, docstring or comment where it has one, otherwise from its type or contents. They report what a file says about itself; no claim in them has been verified.

[Back to the repository guide](../REPOSITORY_GUIDE.md)

## DEXTER_HOLOGRAM_COMPANION

| File | Description |
|---|---|
| [dexter_genesis_embodiment.py](../../DEXTER_HOLOGRAM_COMPANION/dexter_genesis_embodiment.py) | Dexter (DAXDA.IA) Autonomous Holographic Self-Embodiment Engine |
| [dexter_hologram_server.py](../../DEXTER_HOLOGRAM_COMPANION/dexter_hologram_server.py) | Dexter (DAXDA.IA) Interactive Hologram Companion Server |
| [dexter_hologram_ui.html](../../DEXTER_HOLOGRAM_COMPANION/dexter_hologram_ui.html) | Dexter (DAXDA.IA) — Holographic Companion · Nicole Cloned Voice |
| [launch_dexter_hologram.sh](../../DEXTER_HOLOGRAM_COMPANION/launch_dexter_hologram.sh) | Launch script for DEXTER_HOLOGRAM_COMPANION (port 8766 + Nicole XTTS-v2 8767) |
| [nicole_voice_worker.py](../../DEXTER_HOLOGRAM_COMPANION/nicole_voice_worker.py) | Nicole Local Cloned Voice HTTP Worker (Coqui XTTS-v2 on CPU) |
| [test_dexter_hologram_companion.py](../../DEXTER_HOLOGRAM_COMPANION/test_dexter_hologram_companion.py) | Verification test suite for DEXTER_HOLOGRAM_COMPANION. |

## DEXTER_HOLOGRAM_COMPANION/cache

| File | Description |
|---|---|
| [voice_worker.log](../../DEXTER_HOLOGRAM_COMPANION/cache/voice_worker.log) | [Nicole Voice Worker] Listening on http://127.0.0.1:8767 |

## DEXTER_HOLOGRAM_COMPANION/outputs

| File | Description |
|---|---|
| [dexter_self_embodiment.json](../../DEXTER_HOLOGRAM_COMPANION/outputs/dexter_self_embodiment.json) | JSON data with keys: agent, generated_utc, seed_intent, cl16_4_quadratic_norm_Q, cl70_status, cl70_code… |
