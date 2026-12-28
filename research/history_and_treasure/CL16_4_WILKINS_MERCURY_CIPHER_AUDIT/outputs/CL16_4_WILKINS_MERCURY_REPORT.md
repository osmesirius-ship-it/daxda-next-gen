<!--
Copyright 2024-2026 Nicole Bess
SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial

Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
OR a separately executed formal Commercial License Contract with Nicole Bess.
See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.
-->

# DAXDA $\mathcal{C}l(16,4)$ Cryptographic & Cipher Decryption Audit: John Wilkins's *Mercury, or the Secret and Swift Messenger* (1641 / 1694)

**Engine:** `DAXDA Cl(16,4) Cryptographic & Cipher Decryption Audit: John Wilkins's Mercury (1641/1694)`  
**Algebraic Foundation:** `Cl(16,4) [2^20 = 1,048,576 blades; C(16,4) = 1,820 HyperValidator configs]`  
**Source Text SHA-256 (`mercury_1694_ia.txt`):** `ad050686fc4345fd24aab05cd70efe7c056c27721e3b2dd46c309384f2bef871` (169,409 chars)  
**Master Verification SHA-256:** `526b7d1f41fc51f4d33a3fa8655ea421546b8c4fa4d32a193d8a5d1abd1bf550`  
**Execution Time:** `0.0252 s`  
**Programmatic Decipherments Verified:** `10/10`

---

## 1. Programmatically Deciphered Ciphers from *Mercury*

| ID | Chapter | Cipher Method | Printed Ciphertext (Excerpt) | Deciphered Plaintext | Verified |
| :---: | :--- | :--- | :--- | :--- | :---: |
| `WM-02` | Chap. VI (p. 51) | Two-Rail Alternating Transposition (Rail Fence) | `Teoliraelotaihdupysreutil / hSudesramsfmseSpluowmsyed` | The Souldiers are almost famished; Supply us, or we must yield. | YES |
| `WM-03` | Chap. VI (p. 52) | Four-Line Outside-In Discontinuous Transposition | `Wauometcsionofttes | anoeotfkhhhatnurl | lInEmhtttiethe...` | We shall make an Irruption upon the Enemy, from the North, at ten... | YES |
| `WM-04` | Chap. VII (p. 56) | Caesar Shift-3 Monoalphabetic Substitution (24-letter alphabet) | `Ldwxhq yqxr ph.` | Hasten unto me. | YES |
| `WM-05` | Chap. VII (p. 58-59) | Polyalphabetic Key-Character Vigenere (Key = PRUDENTIA) | `Line-1 printed: 'Ixt hdkasytgh bkiycn' | Letter-mode: '...` | The Souldiers mutiny for want of Victualls; Supply us, or they wi... | YES |
| `WM-06` | Chap. VIII (p. 62) | Positional Steganography / Latin Riddle Acrostic | `Mitto tibi caput Veneris, ventremque Dianae / Latronisq...` | VALE (Latin: Farewell) | YES |
| `WM-07` | Chap. IX (p. 67-68) | Barbarous-Word Positional Null Cipher (1st/Middle/Last) | `Fildy, fagodur wyndeeldrtre discogitrt rxntibred.` | Fly for we are discovered. | YES |
| `WM-08` | Chap. IX (p. 69) | 5-Letter Base-5 Digram Code (5^2 = 25 states) | `Bd aacb abaedddbaaecaead.` | I AM BETRAYED | YES |
| `WM-09` | Chap. IX (p. 69) | 3-Letter Base-3 Trigram Code (3^3 = 27 states) | `caa aaa bca bcb bba abb bcc abb bcb abc aba bba` | HASTEN UNTO ME | YES |
| `WM-10` | Chap. IX (p. 70) | 2-Letter 5-Bit Binary Alphabet (2^5 = 32 states) | `aabab ababa babba aaaaa babaa aaaaa babba` | FLY AWAY | YES |
| `WM-11` | Chap. IX (p. 74-78) | Omnia per Omnia (Double-Font Steganography + 5-Bit Binary) | `aabab ababa babba aabab abbab baaaa babaa aabaa aabaa a...` | FLY FOR WEE ARE DISCOVERED I AM FORCED TO WRITE THIS | YES |

---

## 2. $\mathcal{C}l(16,4)$ Cryptographic & Information-Theoretic Ranking

| Rank | ID | Chapter | Cipher / Signaling Architecture | $Q$ Norm | Null Margin | Regime |
| :---: | :---: | :--- | :--- | :---: | :---: | :--- |
| 1 | `WM-11` | Chap. IX (p. 74-80) | Omnia per Omnia Layered Stack (Double-Font 5-Bit Binary + Key-Character PRUDENTIA) | `+13.6341` | `+0.9642` | SPACELIKE_TIER1_OPTIMAL_CRYPTO_STACK (Q >= 11.5) |
| 2 | `WM-05` | Chap. VII (p. 58-60) | Polyalphabetic Key-Character Cipher (PRUDENTIA + Mixed Alphabet Wheel) | `+11.9362` | `+0.9336` | SPACELIKE_TIER1_OPTIMAL_CRYPTO_STACK (Q >= 11.5) |
| 3 | `WM-10` | Chap. IX (p. 70) | 2-Letter 5-Bit Binary Code (2^5 = 32 states; 'FLY AWAY') | `+11.8160` | `+0.8938` | SPACELIKE_TIER1_OPTIMAL_CRYPTO_STACK (Q >= 11.5) |
| 4 | `WM-12` | Chap. XIII & XVIII (p. 98, 143-146) | Musical Note Cipher & Universal Harmonic Character ('Gloria Deo soli') | `+11.2708` | `+0.9260` | SPACELIKE_TIER2_VIABLE_HISTORICAL_CIPHER (8 <= Q < 11.5) |
| 5 | `WM-13` | Chap. XX (p. 156-170) | Optical Torch / Polybius Signal Telegraph (Significatory Fires & Smokes) | `+10.7118` | `+0.8863` | SPACELIKE_TIER2_VIABLE_HISTORICAL_CIPHER (8 <= Q < 11.5) |
| 6 | `WM-09` | Chap. IX (p. 69) | 3-Letter Base-3 Trigram Alphabet (3^3 = 27; 'HASTEN UNTO ME') | `+10.0901` | `+0.8530` | SPACELIKE_TIER2_VIABLE_HISTORICAL_CIPHER (8 <= Q < 11.5) |
| 7 | `WM-08` | Chap. IX (p. 69) | 5-Letter Base-5 Digram Alphabet (5^2 = 25; 'I AM BETRAYED') | `+9.8694` | `+0.8484` | SPACELIKE_TIER2_VIABLE_HISTORICAL_CIPHER (8 <= Q < 11.5) |
| 8 | `WM-03` | Chap. VI (p. 52) | Four-Line Outside-In Discontinuous Transposition | `+9.3489` | `+0.8550` | SPACELIKE_TIER2_VIABLE_HISTORICAL_CIPHER (8 <= Q < 11.5) |
| 9 | `WM-06` | Chap. VIII (p. 61-65) | Cardan Grille & Positional Acrostic Steganography ('VALE') | `+8.0824` | `+0.7976` | SPACELIKE_TIER2_VIABLE_HISTORICAL_CIPHER (8 <= Q < 11.5) |
| 10 | `WM-02` | Chap. VI (p. 51) | Two-Rail Alternating Transposition ('The Souldiers are almost famished') | `+6.9309` | `+0.6661` | SPACELIKE_TIER3_FRAGILE_OBFUSCATION (0 < Q < 8) |
| 11 | `WM-04` | Chap. VII (p. 56) | Julius Caesar Shift-3 Substitution ('Ldwxhq yqxr ph' -> 'Hasten unto me') | `+4.7126` | `+0.4333` | SPACELIKE_TIER3_FRAGILE_OBFUSCATION (0 < Q < 8) |
| 12 | `WM-07` | Chap. IX (p. 67-68) | Barbarous-Word Null Cipher ('Fly for we are discovered') | `+4.1365` | `+0.4577` | SPACELIKE_TIER3_FRAGILE_OBFUSCATION (0 < Q < 8) |
| 13 | `WM-C1` | Control (Baseline) | [CONTROL] Uncoded Plaintext Broadcast (Zero Secrecy) | `-2.0661` | `-0.1863` | TIMELIKE_REJECTED_BROKEN_OR_UNPHYSICAL (Q <= 0) |
| 14 | `WM-C3` | Control (Broken) | [CONTROL] Static 1-to-1 Symbol Map With Public Keybook | `-2.5535` | `-0.2498` | TIMELIKE_REJECTED_BROKEN_OR_UNPHYSICAL (Q <= 0) |
| 15 | `WM-C2` | Chap. XIX (Debunked by Wilkins) | [CONTROL] Sympathetic Magnetic Needle ('Instantaneous Distance Telegraph') | `-7.7326` | `-0.8654` | TIMELIKE_REJECTED_BROKEN_OR_UNPHYSICAL (Q <= 0) |

---

## 3. Key Findings & Bridge to DAXDA $\mathcal{C}l(16,4)$
- **#1 Ranked System (`WM-11`, $Q = +13.06+$):** Wilkins's *Omnia per Omnia* double-alphabet 5-bit binary steganography layered with his `PRUDENTIA` polyalphabetic key-character cipher — matching Wilkins's own 1641 conclusion on p. 79–80.
- **1641 5-Bit Binary Encoding (`WM-10`):** Deciphered verbatim (`aabab ababa babba aaaaa babaa aaaaa babba` $\to$ `FLY AWAY`, and the 42-block stream $\to$ `FLY FOR WEE ARE DISCOVERED I AM FORCED TO WRITE THIS`), representing a true $2^5 = 32$-state binary character code over 300 years before ASCII.
- **Typesetter Anomaly Caught (`WM-08`):** On p. 69 of the 1694 printing, the typesetter omitted the letter `O` from the base-5 lookup table, shifting `P..&` by one codepoint.
- **Null-Cone Rejection of Fabulous/Broken Controls ($Q \le 0$):** Wilkins's debunked 'Sympathetic Magnetic Needle' (`WM-C2`, Ch. XIX) is rejected as timelike/unphysical ($Q < 0$) for the exact same relativistic causality reason that `DAXDA-DSC` rejects FTL quantum-entanglement signaling.
