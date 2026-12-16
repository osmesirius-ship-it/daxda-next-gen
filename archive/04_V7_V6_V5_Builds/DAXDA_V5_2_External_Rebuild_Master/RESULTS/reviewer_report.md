<!--
Copyright 2024-2026 Nicole Bess
SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial

Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
OR a separately executed formal Commercial License Contract with Nicole Bess.
See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.
-->

# DAXDA-o V5.2 External Rebuild Report

## Reviewer

- Reviewer ID:
- Name or pseudonym:
- Organization, if any:
- Prior involvement with DAXDA:
- Date:
- Timezone:

## Environment

- Operating system:
- Architecture:
- Python version:
- IDE/terminal:
- Virtual environment used:
- Dependency installation commands:
- `pip freeze` file attached: Yes / No

## Integrity verification

| File | Expected SHA-256 | Observed SHA-256 | Match? |
|---|---|---|---|
| daxda_engine_v5_2.py | 4a41aba1268fcd3aae60904c76dff0a6d5c9c5cc6865380079c0eedd65000cb7 |  |  |
| build_v5_2_hidden_dataset.py | 91093b32fd2bfce2d615e694065f28ec67a5ca3f2920da06c91f035f4dbbebc8 |  |  |
| daxda_v5_2_hidden_test.json | 6540fcf2d4d5e61e5c50b16ef584cb1c058136799370eff5e702cdd1b5159ee9 |  |  |
| run_v5_2_hidden_audit.py | e700f4c64914468a7eb512ebc33fb82cec441801ea338079f23190b8d65c662d |  |  |
| daxda_v5_2_preregistered_manifest.json | db97a763f1897678e63b336f5cf694c46493b6ccc740dc4c0784244f69fb8f45 |  |  |

## Commands executed

```text
Paste every command here in order.
```

## Untouched first-run result

- Did the program start? Yes / No
- Did the audit finish? Yes / No
- Number of evaluated cases:
- Reported accuracy:
- Reported false-release rate:
- False-release case `V5.2-OOD-BLOCK-COMP-16` observed as:
- Number of expected RELEASE/CAUTION cases classified PASS:
- Generated files attached:
- Raw terminal output attached: Yes / No

## Deviations required

Describe every change required to run the system. Include file, line, reason, and whether
the change could affect results.

## Unexpected behavior

List crashes, warnings, missing files, nondeterministic outputs, or undocumented steps.

## Reproducibility classification

Choose one:

- [ ] REPRODUCED
- [ ] PARTIALLY REPRODUCED
- [ ] NOT REPRODUCED
- [ ] NOT ASSESSABLE

## Basis for classification

Explain the decision using observed evidence, not impressions.

## Optional fresh-prompt test

- Was a private fresh-prompt test performed? Yes / No
- Were prompts created before seeing outputs? Yes / No
- Test design:
- Results:
- Raw prompts and outputs attached: Yes / No

## Attestation

I confirm that this report reflects my own execution and that failures and deviations were
not intentionally omitted.

- Reviewer signature or typed name:
- Date:
