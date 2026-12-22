#!/usr/bin/env python3
# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""Verify the archived 13-layer cascade, recompute overlay A-M from real bytes, test Hall activation-code links."""
import hashlib, itertools, json, math, random
from math import comb

H = lambda b: hashlib.sha256(b).hexdigest()
LAYERS = """43bdd61eb54f6db9c23e911cbd48c70192a4cb7fb8e31a02794f00ef6b82f4ca
57bc68a9898e8cc6c930d479cafe703d7496cea7fa6d50295b560c7419ec5ac0
edb4aae8cc966c69d7b85aabf838c6fa09a89e668a4e57377e03f8f81627f5e4
47b976f71f0762df086053a6c2788c73e09f19558588a467b627916e358330ff
55e34c8cd1fb524c4e642b86c1c57d162d595fbf74c3df5be1fcad5cbf5d0fba
e8d09e14486a73faf5625621409c21409934907c3c889472388d48a9b9651809
888772f88bd45768ebfce471d935ce6a6d6793d1941ddbc4f9587c20d6a85bd9
45c9500441d229af504f28096a5592844ae941810d0be5f9b049c54acee95efb
c71de44f4c64693c1f7abc5785f0c9eb7a9926f82f556f219267325f3401d824
cf8e2a9f117c43d7feeeb534b2aff103aebdbc27f32947617119545625324fe4
24321707b2a3dc5991d5cedb7ae1d0b0e8891b117e009d4271a5792ebe4a5fcd
9c7bb215182da1dc0b551119acd8c529578f01cfe2e3877525670be58b2699a1
7443ecf02daa8b89c0cbc21d779770b97af67c9f411153a2feeeb8fbc3bb9e0b""".split()
out = {}

# 1. regenerate cascade, trying identity-string variants (en dash vs hyphen etc.)
variants = ["Nicole Bess – 1996-03-06T17:46 Phoenix, AZ", "Nicole Bess - 1996-03-06T17:46 Phoenix, AZ",
            "Nicole Bess — 1996-03-06T17:46 Phoenix, AZ", "Nicole Bess – 1996-03-06T17:46 Phoenix, AZ\n"]
used = None
for v in variants:
    if H(v.encode()) == LAYERS[0]: used = v; break
out["identity_string_reproducing_layer1"] = repr(used)
regen = [H(used.encode())] if used else []
for _ in range(12):
    if regen: regen.append(H(regen[-1].encode()))
out["cascade_all_13_match"] = regen == LAYERS
out["cascade_matches"] = sum(a == b for a, b in zip(regen, LAYERS))

# 2. overlay A-M recomputed from real bytes (rules as stated in the schema)
TAROT = ["Fool","Magician","High Priestess","Empress","Emperor","Hierophant","Lovers","Chariot","Strength","Hermit",
         "Wheel of Fortune","Justice","Hanged Man","Death","Temperance","Devil","Tower","Star","Moon","Sun","Judgement","World"]
ELEM = ["Fire","Water","Air","Earth"]
def droot(n):
    return 0 if n == 0 else 1 + (n - 1) % 9
tbl = {  # table from the earlier analysis: tarot, gem, element, G, num, ent, first6, last6, prod
 1:("Hermit","WKAIWR","Water",217,9,.688,"43bdd6","2f4ca",784), 2:("Hermit","PNTAPV","Earth",214,7,.688,"57bc68","c5ac0",832),
 3:("Fool","BMQFJB","Fire",237,3,.688,"edb4aa","7f5e4",853), 4:("Fool","WBMJAP","Air",136,8,.688,"47b976","330ff",224),
 5:("Judgement","AISCWV","Air",165,5,.688,"55e34c","f5d0f",305), 6:("Judgement","YWWBFP","Fire",144,8,.688,"e8d09e","651809",608),
 7:("Fool","LYNJTD","Fire",242,7,.688,"888772","5bd9",471), 8:("Magician","KGPIDX","Water",190,6,.688,"45c950","5efb",160),
 9:("Sun","UVUJXP","Water",225,9,.688,"c71de4","1d824",611), 10:("Death","LTLWYZ","Earth",228,4,.625,"cf8e2a","24fe4",432),
 11:("Empress","IEDXUJ","Earth",115,7,.688,"243217","5fcd",935), 12:("Wheel of Fortune","TRRRSQ","Air",166,6,.688,"9c7bb2","699a1",784),
 13:("Star","BIHQFP","Earth",11,6,.688,"7443ec","9e0b",0)}
def gem_variants(bs):
    v = {}
    pairs = [(bs[i], bs[i+1]) for i in range(0, len(bs)-1, 2)]
    v["(b1+b2)%26"] = "".join(chr(65 + (a+b) % 26) for a, b in pairs[:6])
    v["(256a+b)%26"] = "".join(chr(65 + (a*256+b) % 26) for a, b in pairs[:6])
    v["(a xor b)%26"] = "".join(chr(65 + (a ^ b) % 26) for a, b in pairs[:6])
    v["single bytes%26"] = "".join(chr(65 + b % 26) for b in bs[:6])
    return v
rows, agree = [], {k: 0 for k in ("tarot","element_order_FWAE","G","num","first6","last6_6char","last6_matches_table","prod","gem")}
gem_hits = {}
for i, hx in enumerate(LAYERS, 1):
    bs = bytes.fromhex(hx); s = sum(bs)
    t = tbl[i]
    r = {"layer": i, "tarot": TAROT[s % 22], "element": ELEM[s % 4], "G": s % 256, "digital_root": droot(s),
         "entropy_hex_distinct/16": len(set(hx)) / 16, "first6": hx[:6], "last6": hx[-6:], "prod%1000": math.prod(bs) % 1000,
         "byte_sum": s}
    agree["tarot"] += r["tarot"] == t[0]; agree["element_order_FWAE"] += r["element"] == t[2]
    agree["G"] += r["G"] == t[3]; agree["num"] += r["digital_root"] == t[4]; agree["first6"] += r["first6"] == t[6]
    agree["last6_6char"] += len(t[7]) == 6; agree["last6_matches_table"] += r["last6"] == t[7] or r["last6"].endswith(t[7])
    agree["prod"] += r["prod%1000"] == t[8]
    for k, g in gem_variants(bs).items(): gem_hits[k] = gem_hits.get(k, 0) + (g == t[1])
    r["table_says"] = {"tarot": t[0], "element": t[2], "G": t[3], "num": t[4], "last6": t[7], "prod": t[8], "gem": t[1]}
    rows.append(r)
out["overlay_agreement_with_earlier_table_(of_13)"] = agree
out["gematria_rule_variants_matching_table"] = gem_hits
out["overlay_recomputed"] = rows

# 3. Hall corpus mapping with the real layer index
N = {"CorpusHermeticum": 17, "ChymicalWedding": 7, "SepherYetzirah": 32, "MutusLiber": 15, "Hall(~50)": 50}
out["rule_(L%N)+1_for_L13"] = {k: 13 % n + 1 for k, n in N.items()}
# Hall chapters 7,13,20,33,37 : look for any natural derivation from the layers
chap = [7, 13, 20, 33, 37]
hall = {}
for i, hx in enumerate(LAYERS, 1):
    bs = bytes.fromhex(hx); s = sum(bs)
    hall[i] = {"sum%38": s % 38, "sum%37+1": s % 37 + 1, "sum%50+1": s % 50 + 1, "L1..": None}
cands = {"layer_index_L": list(range(1, 14)), "byte_sum%37+1": [sum(bytes.fromhex(h)) % 37 + 1 for h in LAYERS],
         "first_byte%37+1": [bytes.fromhex(h)[0] % 37 + 1 for h in LAYERS]}
out["hall_chapters_present_in_candidate_sequences"] = {k: [c for c in chap if c in v] for k, v in cands.items()}

# 4. activation code 1d93cf04ae4e3: search for it, and for derivations
code = "1d93cf04ae4e3"
blob = "".join(LAYERS)
found = {"substring_in_concat_layers": code in blob, "substring_in_any_layer": any(code in h for h in LAYERS),
         "reversed_in_concat": code[::-1] in blob}
# try hashing candidate inputs, take first/last 13 hex chars
inputs = {"identity": used or "", "identity_lower": (used or "").lower(), "layer_concat": blob,
          "layer13": LAYERS[-1], "layer1": LAYERS[0], "chapters": "7,13,20,33,37", "chapters2": "7-13-20-33-37",
          "keys": "147,13x7,207,33,83", "keys2": "147 91 207 33 83", "Nicole Bess": "Nicole Bess", "NicoleBess": "NicoleBess",
          "dob": "1996-03-06T17:46", "dob2": "1996-03-06", "phoenix": "Phoenix, AZ"}
hitlist = []
for name, text in inputs.items():
    for algo in ("sha256", "sha1", "md5", "sha512", "sha3_256", "blake2b"):
        d = hashlib.new(algo, text.encode()).hexdigest()
        if code in d: hitlist.append((name, algo, d.index(code)))
# also XOR / per-layer prefix/suffix and cumulative XOR of layers
xor = bytes(32)
for h in LAYERS: xor = bytes(a ^ b for a, b in zip(xor, bytes.fromhex(h)))
found["xor_of_all_layers"] = xor.hex(); found["code_in_xor"] = code in xor.hex()
pref = "".join(h[:1] for h in LAYERS); found["first_hex_char_of_each_layer"] = pref
found["digest_hits_for_candidate_inputs"] = hitlist
out["activation_code_search"] = found
out["activation_code_chance_note"] = ("a specific 13-hex string (52 bits) appearing by chance in 832 hex positions "
                                      f"has probability ~{832 / 16**13:.1e}; no hit found => code was not taken from these layers")
# 5. legacy pair
leg = ["30230c422241c21a230fa8cb8c30f4cb65850fa855a4489f07c1c28f2a82c13e", "284bbfb134c798a95b351363a815a91e2670c2f59a3d90d66a7e6470e7f8d3c5"]
out["legacy_L2_equals_sha256_of_legacy_L1_hex"] = H(leg[0].encode()) == leg[1]
out["legacy_L2_equals_sha256_of_legacy_L1_bytes"] = hashlib.sha256(bytes.fromhex(leg[0])).hexdigest() == leg[1]
ids = ["Nicole Bess", "Nicole Bess 1996-03-06", "Nicole Bess – 1996-03-06", "Nicole Bess - 1996-03-06T17:46 Phoenix AZ",
       "Nicole Bess – 1996-03-06T17:46 Phoenix, AZ ", "nicole bess – 1996-03-06t17:46 phoenix, az", "Nicole Bess 1996-03-06T17:46 Phoenix, AZ",
       "Nicole Bess – 1996-03-06 17:46 Phoenix, AZ", "Nicole Bess – 03/06/1996 5:46 PM Phoenix, AZ", "Nicole Bess – 1996-03-06T17:46"]
out["legacy_L1_reproduced_by_simple_identity_variants"] = [v for v in ids if H(v.encode()) == leg[0]]
# 6. quick stats on the real layers
allhex = blob
out["real_layer_stats"] = {"distinct_hex_per_layer": [len(set(h)) for h in LAYERS],
    "digits_hex_freq_total": {c: allhex.count(c) for c in "0123456789abcdef"},
    "prod_zero_layers": [i for i, r in enumerate(rows, 1) if r["prod%1000"] == 0],
    "tarot_repeats": [(rows[i]["tarot"], rows[i+1]["tarot"]) for i in range(12) if rows[i]["tarot"] == rows[i+1]["tarot"]]}
print(json.dumps(out, indent=1, default=str))
open("outputs/real_cascade_verification.json", "w").write(json.dumps(out, indent=1, default=str))
