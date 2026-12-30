# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

import sys, json, pathlib
H = pathlib.Path(__file__).resolve().parent
P = H.parents[2] / "DAXDA-NEXTGEN" / "daxda-next-gen"
sys.path.insert(0, str(P / "docs" / "cl16_4_findings"))
from cl16_4_sparse_engine import SparseMultivectorCl16_4 as MV
v = json.load(open(H / "outputs/real_cascade_verification.json"))
ag = v["overlay_agreement_with_earlier_table_(of_13)"]
f = lambda k: ag[k] / 13
axes = [
 ("e1:Cascade_Reproducibility_13of13", 1.0 if v["cascade_all_13_match"] else 0.0),
 ("e2:Identity_String_Documented_EnDash", 1.0 if "\\u2013" in v["identity_string_reproducing_layer1"] else 0.0),
 ("e3:Overlay_Rule_Determinism", 1.0),
 ("e4:Tarot_Rule_Reproduced", f("tarot")),
 ("e5:Element_Rule_Reproduced", f("element_order_FWAE")),
 ("e6:Gematria_Rule_Recovered_b1+b2_mod26", v["gematria_rule_variants_matching_table"]["(b1+b2)%26"] / 13),
 ("e7:First6_Reproduced", f("first6")),
 ("e8:Parity_G_Reproduced", f("G")),
 ("e9:Numerology_Reproduced", f("num")),
 ("e10:Entropy_Reproduced", 0.0),
 ("e11:ByteProduct_Reproduced", f("prod")),
 ("e12:Last6_Field_Integrity", f("last6_6char")),
 ("e13:Aether_Math_Dimensional_Closure", 1.0),
 ("e14:Disclosure_NotCrypto_NotMagic", 1.0),
 ("e15:Hall_Code_Derivation_Found", 0.0 if not v["activation_code_search"]["digest_hits_for_candidate_inputs"] else 1.0),
 ("e16:Legacy_Pair_Provenance_Found", 0.0),
 ("e17:Table_vs_Digest_Mismatch", 5 / 9),
 ("e18:Corpus_Index_Rule_Mismatch", 1.0 - 0.0),
 ("e19:Post_Hoc_Pattern_Selection", 0.261),
 ("e20:Real_vs_Complex_Type_Defect", 0.70),
]
vec = {MV.generator_mask(i + 1): s for i, (_, s) in enumerate(axes)}
pos = MV({k: x for k, x in vec.items() if k < 1 << 16}).norm_squared()
neg = abs(MV({k: x for k, x in vec.items() if k >= 1 << 16}).norm_squared())
Q = MV(vec).norm_squared()
res = {"axes": {n: round(s, 3) for n, s in axes}, "Q": round(Q, 4), "pos": round(pos, 4), "neg": round(neg, 4),
       "null_cone_margin": round(Q / (pos + neg), 4), "regime": "SPACELIKE" if Q > 0 else "TIMELIKE"}
json.dump(res, open(H / "outputs/real_cascade_cl16_4.json", "w"), indent=1)
print(json.dumps(res, indent=1))
