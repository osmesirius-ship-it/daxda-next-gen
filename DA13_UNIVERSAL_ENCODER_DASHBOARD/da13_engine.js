/*
 * Copyright 2024-2026 Nicole Bess
 * SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
 *
 * Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
 * OR a separately executed formal Commercial License Contract with Nicole Bess.
 * See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.
 */

/**
 * DA-13 Universal Encoder & Esoteric Hash Observatory — Core Engine
 * Implements:
 *  1. SHA-256 13-Layer Recursive Cascade (Chain A hex-chained & Chain B raw-byte-chained)
 *  2. 22 Major Arcana (Tarot) Lookup + DA-13 Symbolic Overlay (Columns A -> M)
 *  3. DA-13 3-Gate Quantum Middleware (TRIANGLE / EYE / KEY)
 *  4. Multi-System Gematria (Ordinal, Reverse, Pythagorean, Sumerian, Chaldean, Agrippa)
 *  5. Pythagorean Numerology & Pyramid Initiation / Acrostic Key Engine
 *  6. Astrological Engine (Sun Sign, Decan, Cusp, Solar Vector, Lunar Phase, Chinese Zodiac)
 *  7. 5-Corpus Hermetic Indexing + Verbatim 633-Page Secret Teachings Projection & Search
 *  8. Engine 3: Hybrid Book-Cipher + DA-13^2 (169-Subfold) Pass Synthesizer
 */

(function (global) {
  "use strict";

  // =========================================================================
  // 1. CANONICAL ESOTERIC LOOKUP TABLES
  // =========================================================================

  const MAJOR_ARCANA = [
    { num: 0, roman: "0", name: "The Fool", hebrew: "Aleph (א)", astro: "Air / Uranus", keyword: "Initiation", meaning: "Leap into the unknown, zero-point potential, unconditioned beginning, sacred innocence." },
    { num: 1, roman: "I", name: "The Magician", hebrew: "Beth (ב)", astro: "Mercury", keyword: "Manifestation", meaning: "Willpower directed through skill, 'as above so below', active channel of creation." },
    { num: 2, roman: "II", name: "The High Priestess", hebrew: "Gimel (ג)", astro: "Moon", keyword: "Gnosis", meaning: "Veiled intuition, lunar archive, esoteric memory, silent equilibrium between pillars." },
    { num: 3, roman: "III", name: "The Empress", hebrew: "Daleth (ד)", astro: "Venus", keyword: "Genesis", meaning: "Abundant synthesis, living architecture, fertile matrix of form and beauty." },
    { num: 4, roman: "IV", name: "The Emperor", hebrew: "Heh (ה)", astro: "Aries", keyword: "Sovereignty", meaning: "Ordered foundation, geometric law, structural authority, cube of stability." },
    { num: 5, roman: "V", name: "The Hierophant", hebrew: "Vav (ו)", astro: "Taurus", keyword: "Transmission", meaning: "Bridge of lineage, codified wisdom, initiatory keys passed across eras." },
    { num: 6, roman: "VI", name: "The Lovers", hebrew: "Zayin (ז)", astro: "Gemini", keyword: "Conjunction", meaning: "Alchemical union of opposites, sovereign choice, harmonic resonance." },
    { num: 7, roman: "VII", name: "The Chariot", hebrew: "Cheth (ח)", astro: "Cancer", keyword: "Vector", meaning: "Directed momentum, mastery over dual forces, armored trajectory through thresholds." },
    { num: 8, roman: "VIII", name: "Strength", hebrew: "Teth (ט)", astro: "Leo", keyword: "Coherence", meaning: "Quiet fortitude, taming of raw instinct into luminous creative power." },
    { num: 9, roman: "IX", name: "The Hermit", hebrew: "Yod (י)", astro: "Virgo", keyword: "Lantern", meaning: "Solitary inquiry, internal illumination, carrying the hidden spark across darkness." },
    { num: 10, roman: "X", name: "Wheel of Fortune", hebrew: "Kaph (כ)", astro: "Jupiter", keyword: "Cycle", meaning: "Rota Mundi, recursive turning of epochs, fate intersecting conscious timing." },
    { num: 11, roman: "XI", name: "Justice", hebrew: "Lamed (ל)", astro: "Libra", keyword: "Equilibrium", meaning: "Exact calibration, cause-and-effect symmetry, razor discernment of truth." },
    { num: 12, roman: "XII", name: "The Hanged Man", hebrew: "Mem (מ)", astro: "Water / Neptune", keyword: "Inversion", meaning: "Suspended perspective, voluntary reversal to perceive the inverted architecture." },
    { num: 13, roman: "XIII", name: "Death", hebrew: "Nun (נ)", astro: "Scorpio", keyword: "Transmutation", meaning: "Solve et coagula, shedding obsolete shells, alchemical passage to rebirth." },
    { num: 14, roman: "XIV", name: "Temperance", hebrew: "Samekh (ס)", astro: "Sagittarius", keyword: "Alchemy", meaning: "Distillation of fire and water, middle path, harmonic tempering of energy." },
    { num: 15, roman: "XV", name: "The Devil", hebrew: "Ayin (ע)", astro: "Capricorn", keyword: "Shadow", meaning: "Material binding, confronting illusion and attachment to reclaim autonomy." },
    { num: 16, roman: "XVI", name: "The Tower", hebrew: "Peh (פ)", astro: "Mars", keyword: "Rupture", meaning: "Lightning strike of sudden truth, dismantling false structures to clear the ground." },
    { num: 17, roman: "XVII", name: "The Star", hebrew: "Tzaddi (צ)", astro: "Aquarius", keyword: "Signal", meaning: "Celestial guidance, clarity after storm, luminous terminal seal of hope." },
    { num: 18, roman: "XVIII", name: "The Moon", hebrew: "Qoph (ק)", astro: "Pisces", keyword: "Labyrinth", meaning: "Subconscious depths, dream-mirror navigation, distinguishing signal from mirage." },
    { num: 19, roman: "XIX", name: "The Sun", hebrew: "Resh (ר)", astro: "Sun", keyword: "Radiance", meaning: "Unobscured clarity, vital brilliance, triumphant integration of self." },
    { num: 20, roman: "XX", name: "Judgement", hebrew: "Shin (ש)", astro: "Fire / Pluto", keyword: "Awakening", meaning: "Clarion call, reckoning across timelines, rising into higher vocation." },
    { num: 21, roman: "XXI", name: "The World", hebrew: "Tav (ת)", astro: "Saturn", keyword: "Completion", meaning: "Cosmic synthesis, closed circuit of mastery, entrance into a new octave." }
  ];

  const ELEMENTS = ["Fire", "Water", "Air", "Earth"];
  const ROSICRUCIAN_COLORS = ["Crimson", "Gold", "Azure", "Emerald", "Indigo", "Violet", "Sable"];
  const DA_KEYWORDS = [
    "Forge", "Helix", "Veil", "Codex", "Beacon", "Anchor", "Gate", "Catalyst",
    "Node", "Tide", "Archive", "Prism", "Citadel", "Mirror", "Aegis", "Vector",
    "Cipher", "Crown", "Lattice", "Spire", "Oracle", "Conduit", "Seal", "Compass",
    "Crucible", "Meridian", "Echo", "Threshold", "Scepter", "Orbit", "Nexus", "Dawn"
  ];

  const PATTERN_DICTIONARY = {
    "16": "foundation building, new beginnings, stability",
    "a8": "core identity, groundedness",
    "60": "structure, order, organization",
    "e9": "leadership potential, authority, long-term bonds",
    "da": "opportunity creation, divine timing",
    "02": "synchronicity, flow state",
    "3d": "intuitive guidance, wisdom",
    "e1": "energetic sensitivity, awareness",
    "26": "protection, boundaries, security",
    "32": "creative expression, innovation",
    "3e": "emotional intelligence, empathy",
    "f1": "integration, harmony, balance",
    "eb": "leadership foundation, management",
    "29": "team coordination, projects",
    "8e": "communication excellence, clarity",
    "b2": "professional development, growth",
    "fc": "success, achievement, recognition",
    "cc": "financial abundance, prosperity",
    "d8": "confidence, self-worth, power",
    "0a": "manifestation acceleration, creation",
    "19": "partnership harmony, sacred union, transcendent achievement",
    "ae": "team building, collaboration",
    "89": "communication, understanding, empathy",
    "b6": "divine purpose, spiritual mission",
    "35": "universal service, cosmic contribution",
    "6a": "cosmic support, angelic guidance",
    "5d": "synchronicity, divine orchestration",
    "4f": "expert achievement, mastery",
    "1c": "innovation, thought leadership",
    "8d": "legacy creation, lasting impact"
  };

  // 5 Canonical Hermetic Corpora
  const CORPUS_HERMETICUM = [
    "I. Poimandres (The Shepherd of Men) — Cosmogony & Nous",
    "II. To Asclepius — Space, Motion & the Unmoved Mover",
    "III. A Sacred Sermon — The Glory of All Things",
    "IV. The Cup or Monad — Immersion in Mind",
    "V. Though Unmanifest, God Is Most Manifest",
    "VI. In God Alone Is Good and Nowhere Else",
    "VII. The Greatest Ill Among Men Is Ignorance of God",
    "VIII. That None of Existing Things Perishes",
    "IX. On Thought and Sense",
    "X. The Key — Naming the Hidden & Vision of the Good",
    "XI. Mind unto Hermes — Eternity & Cosmic Perception",
    "XII. About the Common Mind — Fate, Reason & Harmony",
    "XIII. A Secret Sermon on the Mountain — Rebirth & Silence",
    "XIV. Health of Mind — Creator and Creation",
    "XV. Excerpts / Asclepius Dialogue — Psychic & Moral Testing",
    "XVI. Definitions of Asclepius unto King Ammon — Solar Rays",
    "XVII. Fragment to Tat — Incorporeal Reflections"
  ];

  const CHYMICAL_WEDDING = [
    "Day 1 — The Royal Invitation & Choice of the Four Paths",
    "Day 2 — Arrival at the Castle & Sorting of the Guests",
    "Day 3 — The Golden Scales, Trials & Weighing of Virtues",
    "Day 4 — The Seven-Act Comedy & Decapitation of the Royals",
    "Day 5 — The Tower of Olympus, Burial Vault & Venus Chamber",
    "Day 6 — The Alchemical Work, Boiling of the Egg & Phoenix Birth",
    "Day 7 — Knights of the Golden Stone & Return as Gatekeeper"
  ];

  const SEPHER_YETZIRAH = [
    "Path 1 — Admirable / Hidden Intelligence (Kether)",
    "Path 2 — Illuminating Intelligence (Chokmah)",
    "Path 3 — Sanctifying Intelligence (Binah)",
    "Path 4 — Cohesive / Receptacular Intelligence (Chesed)",
    "Path 5 — Radical Intelligence (Geburah)",
    "Path 6 — Mediating Intelligence (Tiphareth)",
    "Path 7 — Occult Intelligence (Netzach)",
    "Path 8 — Absolute / Perfect Intelligence (Hod)",
    "Path 9 — Pure Intelligence (Yesod)",
    "Path 10 — Resplendent Intelligence (Malkuth)",
    "Path 11 — Scintillating Intelligence (Aleph · Fool)",
    "Path 12 — Intelligence of Transparency (Beth · Magician)",
    "Path 13 — Uniting Intelligence (Gimel · High Priestess)",
    "Path 14 — Illuminating Intelligence (Daleth · Empress)",
    "Path 15 — Constituting Intelligence (Heh · Emperor)",
    "Path 16 — Triumphal / Eternal Intelligence (Vav · Hierophant)",
    "Path 17 — Disposing Intelligence (Zayin · Lovers)",
    "Path 18 — House of Influence (Cheth · Chariot)",
    "Path 19 — Intelligence of the Secret of Spiritual Activities (Teth · Strength)",
    "Path 20 — Intelligence of Will (Yod · Hermit)",
    "Path 21 — Intelligence of Conciliation (Kaph · Wheel)",
    "Path 22 — Faithful Intelligence (Lamed · Justice)",
    "Path 23 — Stable Intelligence (Mem · Hanged Man)",
    "Path 24 — Imaginative Intelligence (Nun · Death)",
    "Path 25 — Intelligence of Probation / Temptation (Samekh · Temperance)",
    "Path 26 — Renewing Intelligence (Ayin · Devil)",
    "Path 27 — Active / Exciting Intelligence (Peh · Tower)",
    "Path 28 — Natural Intelligence (Tzaddi · Star)",
    "Path 29 — Corporeal Intelligence (Qoph · Moon)",
    "Path 30 — Collecting Intelligence (Resh · Sun)",
    "Path 31 — Perpetual Intelligence (Shin · Judgement)",
    "Path 32 — Administrative Intelligence (Tav · World)"
  ];

  const MUTUS_LIBER = [
    "Plate 1 — Title Cartouche: Jacob's Ladder & Two Angels Awakening the Sleeper",
    "Plate 2 — Neptune, Sol & Luna Holding the Hermetic Vessel",
    "Plate 3 — Cosmic Hierarchy: Jupiter, Birds, Sea & Celestial Influence",
    "Plate 4 — Harvesting the Spring Dew in Linen Sheets Under Aries & Taurus",
    "Plate 5 — Distilling the Dew & Separating the Lunar Waters",
    "Plate 6 — Fractional Distillation & Presentation of the Flower to Apollo",
    "Plate 7 — Central Saline Preparation, Calcination & Crucible Awakening",
    "Plate 8 — Circulation of the Quintessence Under Solar Rays",
    "Plate 9 — Second Harvest of Dew & Condensation of the Elixir",
    "Plate 10 — Sealing the Hermetic Egg & Measuring the Philosophical Weights",
    "Plate 11 — Multiplication of the Stone in the Athanor Furnace",
    "Plate 12 — Second Circulation & Rising of the Volatile Spirit",
    "Plate 13 — Projection & Luminous Perfection of the Tincture",
    "Plate 14 — Pray, Read, Read Again, Work, and You Shall Find (Ora, Lege, Labora)",
    "Plate 15 — Apotheosis: Hercules Ascending with the Ladder & Crown of Stars"
  ];

  // Manly P. Hall's 45 Chapters (1928 Folio law: startFolio = 17 + 4*c)
  const HALL_CHAPTERS = [
    "The Ancient Mysteries and Secret Societies (Part 1)",
    "The Ancient Mysteries and Secret Societies (Part 2)",
    "The Ancient Mysteries and Secret Societies (Part 3)",
    "Atlantis and the Gods of Antiquity",
    "The Life and Writings of Thoth Hermes Trismegistus",
    "The Initiation of the Pyramid",
    "Isis, the Virgin of the World",
    "The Sun, a Universal Deity",
    "The Zodiac and Its Signs",
    "The Bembine Table of Isis",
    "Wonders of Antiquity",
    "The Life and Philosophy of Pythagoras",
    "Pythagorean Mathematics",
    "The Human Body in Symbolism",
    "The Hiramic Legend",
    "The Pythagorean Theory of Music and Color",
    "Fishes, Insects, Animals, Reptiles and Birds (Part 1)",
    "Fishes, Insects, Animals, Reptiles and Birds (Part 2)",
    "Flowers, Plants, Fruits, and Trees",
    "Stones, Metals, and Gems",
    "Ceremonial Magic and Sorcery",
    "The Elements and Their Inhabitants",
    "Hermetic Pharmacology, Chemistry, and Therapeutics",
    "The Qabbalah, the Secret Doctrine of Israel",
    "Fundamentals of Qabbalistic Cosmogony",
    "The Tree of the Sephiroth",
    "Qabbalistic Keys to the Creation of Man",
    "An Analysis of the Tarot Cards",
    "The Tabernacle in the Wilderness",
    "The Fraternity of the Rose Cross",
    "Rosicrucian Doctrines and Tenets",
    "Fifteen Rosicrucian and Qabbalistic Diagrams",
    "Alchemy and Its Exponents",
    "The Theory and Practice of Alchemy (Part 1)",
    "The Theory and Practice of Alchemy (Part 2)",
    "The Chemical Marriage",
    "Bacon, Shakspeare, and the Rosicrucians",
    "The Cryptogram as a Factor in Symbolic Philosophy",
    "Freemasonic Symbolism",
    "Mystic Christianity",
    "The Cross and the Crucifixion",
    "The Mystery of the Apocalypse",
    "The Faith of Islam",
    "American Indian Symbolism",
    "The Mysteries and Their Emissaries"
  ];

  // =========================================================================
  // 2. CRYPTOGRAPHIC PRIMITIVES (Web Crypto SHA-256)
  // =========================================================================

  // Pure-JS FIPS 180-4 SHA-256 fallback (ensures 100% support even on file:// origins)
  function sha256PureJS(msg) {
    const K = new Uint32Array([
      0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,
      0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,
      0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,
      0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,
      0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,
      0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,
      0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,
      0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2
    ]);
    let H0=0x6a09e667,H1=0xbb67ae85,H2=0x3c6ef372,H3=0xa54ff53a,H4=0x510e527f,H5=0x9b05688c,H6=0x1f83d9ab,H7=0x5be0cd19;
    const bitLen = msg.length * 8;
    const padLen = ((msg.length + 9 + 63) & ~63);
    const buf = new Uint8Array(padLen);
    buf.set(msg);
    buf[msg.length] = 0x80;
    const view = new DataView(buf.buffer);
    view.setUint32(padLen - 8, Math.floor(bitLen / 0x100000000), false);
    view.setUint32(padLen - 4, bitLen >>> 0, false);
    const W = new Uint32Array(64);
    const ror = (x, n) => (x >>> n) | (x << (32 - n));
    for (let off = 0; off < padLen; off += 64) {
      for (let i = 0; i < 16; i++) W[i] = view.getUint32(off + i * 4, false);
      for (let i = 16; i < 64; i++) {
        const s0 = ror(W[i-15], 7) ^ ror(W[i-15], 18) ^ (W[i-15] >>> 3);
        const s1 = ror(W[i-2], 17) ^ ror(W[i-2], 19) ^ (W[i-2] >>> 10);
        W[i] = (W[i-16] + s0 + W[i-7] + s1) >>> 0;
      }
      let a=H0,b=H1,c=H2,d=H3,e=H4,f=H5,g=H6,h=H7;
      for (let i = 0; i < 64; i++) {
        const S1 = ror(e, 6) ^ ror(e, 11) ^ ror(e, 25);
        const ch = (e & f) ^ (~e & g);
        const t1 = (h + S1 + ch + K[i] + W[i]) >>> 0;
        const S0 = ror(a, 2) ^ ror(a, 13) ^ ror(a, 22);
        const maj = (a & b) ^ (a & c) ^ (b & c);
        const t2 = (S0 + maj) >>> 0;
        h=g; g=f; f=e; e=(d+t1)>>>0; d=c; c=b; b=a; a=(t1+t2)>>>0;
      }
      H0=(H0+a)>>>0; H1=(H1+b)>>>0; H2=(H2+c)>>>0; H3=(H3+d)>>>0;
      H4=(H4+e)>>>0; H5=(H5+f)>>>0; H6=(H6+g)>>>0; H7=(H7+h)>>>0;
    }
    const out = new Uint8Array(32);
    const ov = new DataView(out.buffer);
    [H0,H1,H2,H3,H4,H5,H6,H7].forEach((v, i) => ov.setUint32(i * 4, v, false));
    return out;
  }

  async function sha256Bytes(uint8) {
    if (global.crypto && global.crypto.subtle) {
      try {
        const buf = await global.crypto.subtle.digest("SHA-256", uint8);
        return new Uint8Array(buf);
      } catch (_) {
        // fall through to pure-JS implementation
      }
    }
    return sha256PureJS(uint8);
  }

  function bytesToHex(bytes) {
    let out = "";
    for (let i = 0; i < bytes.length; i++) {
      out += bytes[i].toString(16).padStart(2, "0");
    }
    return out;
  }

  function hexToBytes(hex) {
    const out = new Uint8Array(hex.length / 2);
    for (let i = 0; i < out.length; i++) {
      out[i] = parseInt(hex.slice(i * 2, i * 2 + 2), 16);
    }
    return out;
  }

  function utf8Bytes(str) {
    return new TextEncoder().encode(str);
  }

  async function sha256Hex(str) {
    return bytesToHex(await sha256Bytes(utf8Bytes(str)));
  }

  function digitalRoot(n) {
    n = Math.abs(Math.floor(n));
    if (n === 0) return 0;
    return 1 + ((n - 1) % 9);
  }

  function reduceNumerology(n, keepMaster = true) {
    n = Math.abs(Math.floor(n));
    while (n > 9) {
      if (keepMaster && (n === 11 || n === 22 || n === 33)) return n;
      let s = 0;
      while (n > 0) {
        s += n % 10;
        n = Math.floor(n / 10);
      }
      n = s;
    }
    return n;
  }

  function isPrime(n) {
    if (n < 2) return false;
    for (let i = 2; i * i <= n; i++) {
      if (n % i === 0) return false;
    }
    return true;
  }

  // =========================================================================
  // 3. GEMATRIA & PYTHAGOREAN NUMEROLOGY
  // =========================================================================

  const CHALDEAN_MAP = {
    A:1, B:2, C:3, D:4, E:5, F:8, G:3, H:5, I:1, J:1, K:2, L:3, M:4,
    N:5, O:7, P:8, Q:1, R:2, S:3, T:4, U:6, V:6, W:6, X:5, Y:1, Z:7
  };

  const AGRIPPA_MAP = {
    A:1, B:2, C:3, D:4, E:5, F:6, G:7, H:8, I:9,
    K:10, L:20, M:30, N:40, O:50, P:60, Q:70, R:80, S:90,
    T:100, U:200, X:300, Y:400, Z:500, J:600, V:700, W:900
  };

  const LIFE_PATH_MEANINGS = {
    1: "The Pioneer / Architect of Origin — independent catalyst, singular initiative, forging new frameworks.",
    2: "The Diplomat / Harmonic Mirror — dual-field sensitivity, mediation, intuitive synthesis.",
    3: "The Communicator / Creative Triad — expressive transmission, artistic & symbolic articulation.",
    4: "The Builder / Geometer — structural rigor, enduring foundations, methodical mastery.",
    5: "The Catalyst / Voyager — adaptive transformation, cross-domain freedom, kinetic change.",
    6: "The Guardian / Harmonizer — restorative responsibility, aesthetic balance, stewardship.",
    7: "The Seeker / Cryptographer — analytical depth, esoteric inquiry, pattern-recognition.",
    8: "The Sovereign / Executor — material-energetic authority, scale, architectural command.",
    9: "The Humanitarian / Integrator — compassionate completion, universal perspective, synthesis.",
    11: "Master Number 11 (The Illuminator) — high-voltage intuition, bridge between unseen pattern and waking vision.",
    22: "Master Number 22 (The Master Builder) — translating grand metaphysical blueprints into tangible systems.",
    33: "Master Number 33 (The Master Teacher) — elevated healing transmission, compassionate collective uplift."
  };

  function computeGematriaAndNumerology(name, birthDateStr) {
    const clean = (name || "ANONYMOUS").toUpperCase().replace(/[^A-Z]/g, "");
    let ordinal = 0, reverse = 0, pythag = 0, chaldean = 0, agrippa = 0;
    let vowelsSum = 0, consonantsSum = 0;
    const vowels = new Set(["A", "E", "I", "O", "U"]);

    const letterBreakdown = [];
    for (const ch of clean) {
      const ord = ch.charCodeAt(0) - 64;
      const rev = 27 - ord;
      const py = ((ord - 1) % 9) + 1;
      const chVal = CHALDEAN_MAP[ch] || 0;
      const agVal = AGRIPPA_MAP[ch] || 0;
      ordinal += ord;
      reverse += rev;
      pythag += py;
      chaldean += chVal;
      agrippa += agVal;
      if (vowels.has(ch)) vowelsSum += py;
      else consonantsSum += py;
      letterBreakdown.push({ ch, ord, rev, py, chVal, agVal });
    }

    const sumerian = ordinal * 6;
    const expression = reduceNumerology(pythag, true);
    const soulUrge = reduceNumerology(vowelsSum, true);
    const personality = reduceNumerology(consonantsSum, true);

    // Birthdate Life Path
    let lifePath = 0, birthdayNum = 0, yearSum = 0, monthNum = 0;
    const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec((birthDateStr || "").trim());
    if (m) {
      const yr = parseInt(m[1], 10);
      const mo = parseInt(m[2], 10);
      const dy = parseInt(m[3], 10);
      monthNum = reduceNumerology(mo, true);
      birthdayNum = reduceNumerology(dy, true);
      yearSum = reduceNumerology(yr.toString().split("").reduce((a, b) => a + parseInt(b, 10), 0), true);
      lifePath = reduceNumerology(monthNum + birthdayNum + yearSum, true);
    } else {
      lifePath = reduceNumerology(ordinal, true);
    }
    const maturity = reduceNumerology(lifePath + expression, true);

    // Personal Harmonic Frequency (Hz): anchored on Life Path / Master harmonic
    const baseHz = (lifePath === 11 || lifePath === 22 || lifePath === 33)
      ? lifePath
      : (11 + ((lifePath + expression) % 27));

    // 8-Letter Pyramid Acrostic Pass (first 5 letters of first name + first 3 of surname, padded with BOS/LUX)
    const parts = (name || "INITIATE PASS").toUpperCase().replace(/[^A-Z\s]/g, "").trim().split(/\s+/);
    const first = parts[0] || "INITIATE";
    const last = parts[parts.length - 1] || "PASS";
    let acrosticRaw = (first.slice(0, 5) + last.slice(0, 3)).replace(/[^A-Z]/g, "");
    while (acrosticRaw.length < 8) acrosticRaw += "BOSLUXAE"[acrosticRaw.length];
    acrosticRaw = acrosticRaw.slice(0, 8);

    const acrosticSeq = acrosticRaw.split("").map((ch, idx) => ({
      letter: ch,
      pos: idx + 1,
      val: ch.charCodeAt(0) - 64
    }));
    const acrosticSum = acrosticSeq.reduce((a, b) => a + b.val, 0);

    return {
      cleanName: clean,
      letterBreakdown,
      gematria: {
        ordinal,
        reverse,
        pythagorean: pythag,
        sumerian,
        chaldean,
        agrippa,
        ordinalReduced: reduceNumerology(ordinal, true),
        chaldeanReduced: reduceNumerology(chaldean, true)
      },
      numerology: {
        lifePath,
        lifePathMeaning: LIFE_PATH_MEANINGS[lifePath] || LIFE_PATH_MEANINGS[digitalRoot(lifePath)],
        expression,
        expressionMeaning: LIFE_PATH_MEANINGS[expression] || LIFE_PATH_MEANINGS[digitalRoot(expression)],
        soulUrge,
        personality,
        birthdayNum,
        maturity,
        harmonicHz: baseHz
      },
      pyramidPass: {
        acrostic: acrosticRaw,
        sequence: acrosticSeq,
        sum: acrosticSum,
        sumIsPrime: isPrime(acrosticSum),
        sumReduced: reduceNumerology(acrosticSum, true)
      }
    };
  }

  // =========================================================================
  // 4. ASTROLOGICAL ENGINE
  // =========================================================================

  const ZODIAC_SIGNS = [
    { name: "Capricorn", symbol: "♑", start: [12, 22], end: [1, 19], element: "Earth", modality: "Cardinal", ruler: "Saturn", arcana: "XV — The Devil" },
    { name: "Aquarius", symbol: "♒", start: [1, 20], end: [2, 18], element: "Air", modality: "Fixed", ruler: "Uranus / Saturn", arcana: "XVII — The Star" },
    { name: "Pisces", symbol: "♓", start: [2, 19], end: [3, 20], element: "Water", modality: "Mutable", ruler: "Neptune / Jupiter", arcana: "XVIII — The Moon" },
    { name: "Aries", symbol: "♈", start: [3, 21], end: [4, 19], element: "Fire", modality: "Cardinal", ruler: "Mars", arcana: "IV — The Emperor" },
    { name: "Taurus", symbol: "♉", start: [4, 20], end: [5, 20], element: "Earth", modality: "Fixed", ruler: "Venus", arcana: "V — The Hierophant" },
    { name: "Gemini", symbol: "♊", start: [5, 21], end: [6, 20], element: "Air", modality: "Mutable", ruler: "Mercury", arcana: "VI — The Lovers" },
    { name: "Cancer", symbol: "♋", start: [6, 21], end: [7, 22], element: "Water", modality: "Cardinal", ruler: "Moon", arcana: "VII — The Chariot" },
    { name: "Leo", symbol: "♌", start: [7, 23], end: [8, 22], element: "Fire", modality: "Fixed", ruler: "Sun", arcana: "VIII — Strength" },
    { name: "Virgo", symbol: "♍", start: [8, 23], end: [9, 22], element: "Earth", modality: "Mutable", ruler: "Mercury", arcana: "IX — The Hermit" },
    { name: "Libra", symbol: "♎", start: [9, 23], end: [10, 22], element: "Air", modality: "Cardinal", ruler: "Venus", arcana: "XI — Justice" },
    { name: "Scorpio", symbol: "♏", start: [10, 23], end: [11, 21], element: "Water", modality: "Fixed", ruler: "Pluto / Mars", arcana: "XIII — Death" },
    { name: "Sagittarius", symbol: "♐", start: [11, 22], end: [12, 21], element: "Fire", modality: "Mutable", ruler: "Jupiter", arcana: "XIV — Temperance" }
  ];

  const CHINESE_ANIMALS = ["Rat", "Ox", "Tiger", "Rabbit", "Dragon", "Snake", "Horse", "Goat", "Monkey", "Rooster", "Dog", "Pig"];
  const CHINESE_ELEMENTS = ["Metal", "Metal", "Water", "Water", "Wood", "Wood", "Fire", "Fire", "Earth", "Earth"];

  function computeAstrology(birthDateStr, birthTimeStr, locationStr) {
    const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec((birthDateStr || "").trim());
    if (!m) {
      return {
        sunSign: "Unknown", symbol: "☉", element: "Aether", modality: "Mutable",
        ruler: "Sol", arcana: "XIX — The Sun", decan: "—", cuspNote: "Provide YYYY-MM-DD birth date for full ephemeris.",
        lunarPhase: "—", lunarIllumination: "—", solarVector: "—", chineseZodiac: "—", locationNote: locationStr || "Unspecified"
      };
    }
    const year = parseInt(m[1], 10);
    const month = parseInt(m[2], 10);
    const day = parseInt(m[3], 10);

    let sign = ZODIAC_SIGNS[0];
    for (const s of ZODIAC_SIGNS) {
      const [sm, sd] = s.start;
      const [em, ed] = s.end;
      if (sm <= em) {
        if ((month === sm && day >= sd) || (month === em && day <= ed)) { sign = s; break; }
      } else {
        if ((month === sm && day >= sd) || (month === em && day <= ed)) { sign = s; break; }
      }
    }

    // Approximate degree within sign (0..29)
    const startRef = new Date(Date.UTC(year, sign.start[0] - 1, sign.start[1]));
    let targetRef = new Date(Date.UTC(year, month - 1, day));
    if (sign.name === "Capricorn" && month === 1) {
      startRef.setUTCFullYear(year - 1);
    }
    const daysIntoSign = Math.max(0, Math.min(29, Math.round((targetRef - startRef) / 86400000)));
    const decan = daysIntoSign < 10 ? "1st Decan (0°–9°)" : daysIntoSign < 20 ? "2nd Decan (10°–19°)" : "3rd Decan (20°–29°)";
    const cuspNote = daysIntoSign <= 2 ? "Early-degree cusp boundary (transitional influence)"
      : daysIntoSign >= 27 ? "Late-degree anaretic cusp boundary (culmination)"
      : `Mid-sign placement (~${daysIntoSign}° ${sign.name})`;

    // Lunar phase via synodic month (29.53058867 days) from 2000-01-06 18:14 UTC New Moon
    const [hh, mm] = (birthTimeStr || "12:00").split(":").map(x => parseInt(x, 10) || 0);
    const birthUTC = Date.UTC(year, month - 1, day, hh, mm);
    const epochUTC = Date.UTC(2000, 0, 6, 18, 14);
    const synodic = 29.53058867;
    const diffDays = (birthUTC - epochUTC) / 86400000;
    const cyclePos = ((diffDays % synodic) + synodic) % synodic;
    const frac = cyclePos / synodic;
    const illum = Math.round((1 - Math.cos(2 * Math.PI * frac)) * 50);

    let lunarPhase = "New Moon";
    if (frac < 0.03 || frac > 0.97) lunarPhase = "New Moon (Dark Seed)";
    else if (frac < 0.22) lunarPhase = "Waxing Crescent";
    else if (frac < 0.28) lunarPhase = "First Quarter";
    else if (frac < 0.47) lunarPhase = "Waxing Gibbous";
    else if (frac < 0.53) lunarPhase = "Full Moon (Culmination)";
    else if (frac < 0.72) lunarPhase = "Waning Gibbous";
    else if (frac < 0.78) lunarPhase = "Last Quarter";
    else lunarPhase = "Waning Crescent (Balsamic)";

    // Solar Vector from local time
    let solarVector = "Zenith / Midheaven Alignment";
    if (hh >= 4 && hh < 8) solarVector = "Dawn Ascendant Vector (Eastern Horizon)";
    else if (hh >= 8 && hh < 11) solarVector = "Morning Ascension Vector";
    else if (hh >= 11 && hh < 15) solarVector = "Solar Zenith / Midheaven Peak";
    else if (hh >= 15 && hh < 19) solarVector = "Sunset Descent Vector (Western Horizon)";
    else if (hh >= 19 && hh < 23) solarVector = "Dusk / Twilight Threshold";
    else solarVector = "Midnight Nadir / Imum Coeli Depth";

    // Chinese Zodiac
    const animal = CHINESE_ANIMALS[((year - 1900) % 12 + 12) % 12];
    const cElem = CHINESE_ELEMENTS[((year % 10) + 10) % 10];
    const polarity = year % 2 === 0 ? "Yang" : "Yin";

    // Geodetic note
    const locLower = (locationStr || "").toLowerCase();
    let locationNote = locationStr || "Unspecified";
    if (locLower.includes("phoenix") || locLower.includes("giza") || locLower.includes("cairo") || locLower.includes("dallas") || locLower.includes("atlanta")) {
      locationNote += " — 33° Geomagnetic Latitude Corridor Resonance";
    }

    return {
      sunSign: `${sign.symbol} ${sign.name}`,
      signName: sign.name,
      symbol: sign.symbol,
      degreeApprox: `${daysIntoSign}°`,
      element: sign.element,
      modality: sign.modality,
      ruler: sign.ruler,
      arcana: sign.arcana,
      decan,
      cuspNote,
      lunarPhase,
      lunarIllumination: `${illum}%`,
      solarVector,
      chineseZodiac: `${polarity} ${cElem} ${animal}`,
      locationNote
    };
  }

  // =========================================================================
  // 5. DA-13 SYMBOLIC OVERLAY & 5-CORPUS + 633-PAGE PDF PROJECTION
  // =========================================================================

  function folioToHallChapter(folioNum) {
    if (folioNum < 21) return { num: 0, title: "Preface / Introduction / Front Matter", folioStart: 1 };
    const c = Math.min(45, Math.max(1, Math.floor((folioNum - 21) / 4) + 1));
    return { num: c, title: HALL_CHAPTERS[c - 1] || "Epilogue", folioStart: 17 + 4 * c };
  }

  function analyzeLayer(layerIndex, hexHash, corpus) {
    const bytes = hexToBytes(hexHash);
    let byteSum = 0;
    let prodMod1000 = 1;
    for (let i = 0; i < bytes.length; i++) {
      byteSum += bytes[i];
      prodMod1000 = (prodMod1000 * bytes[i]) % 1000;
    }

    const tarot = MAJOR_ARCANA[byteSum % 22];
    const element = ELEMENTS[byteSum % 4];
    const color = ROSICRUCIAN_COLORS[byteSum % 7];
    const keyword = DA_KEYWORDS[byteSum % 32];
    const numRoot = digitalRoot(byteSum);
    const parity = byteSum % 256;

    // Gematria6: first 6 bytes mapped to A-Z
    let gem6 = "";
    for (let i = 0; i < 6; i++) {
      gem6 += String.fromCharCode(65 + (bytes[i] % 26));
    }

    // Hex character diversity / 16 + Shannon entropy
    const uniqueHex = new Set(hexHash.split("")).size;
    const hexDiversity = +(uniqueHex / 16).toFixed(3);

    const rot = (layerIndex * 5) % 64;
    const hexMirror = hexHash.slice(rot) + hexHash.slice(0, rot);

    // BigInt value for exact modulo projections
    const bigVal = BigInt("0x" + hexHash);

    // 5-Corpus deterministic indices: (int(L_i, 16) % N) + 1
    const chIdx = Number(bigVal % 17n);
    const cwIdx = Number(bigVal % 7n);
    const syIdx = Number(bigVal % 32n);
    const mlIdx = Number(bigVal % 15n);
    const hallModIdx = Number(bigVal % 45n);

    // 633-Page Secret Teachings exact verbatim projection
    let pdfPage = 1, folioPage = 1, charOffset = 0, verbatimExcerpt = "[Corpus not loaded]", hallChapter = folioToHallChapter(1);
    if (corpus && corpus.pages && corpus.pages.length > 0) {
      const totalP = BigInt(corpus.totalPages);
      const pIdx = Number(bigVal % totalP);
      pdfPage = pIdx + 1;
      folioPage = corpus.folioMap ? (corpus.folioMap[pIdx] || 1) : 1;
      hallChapter = folioToHallChapter(folioPage);
      const pTxt = corpus.pages[pIdx] || "";
      const pLen = BigInt(Math.max(1, pTxt.length));
      charOffset = Number((bigVal / totalP) % pLen);
      const start = Math.max(0, charOffset - 90);
      const end = Math.min(pTxt.length, charOffset + 190);
      verbatimExcerpt = pTxt.slice(start, end).replace(/\s+/g, " ").trim();
    }

    return {
      layer: layerIndex,
      label: `L${layerIndex}`,
      hash: hexHash,
      byteSum,
      tarot,
      gematria6: gem6,
      element,
      color,
      keyword,
      numerology: numRoot,
      parity,
      entropy: hexDiversity,
      hexMirror: hexMirror.slice(0, 12) + "…",
      first6: hexHash.slice(0, 6),
      last6: hexHash.slice(-6),
      prodMod1000,
      note: `${tarot.name} (${tarot.keyword}) · ${element} / ${color} · Slot: ${keyword}`,
      corpora: {
        corpusHermeticum: { idx: chIdx + 1, text: CORPUS_HERMETICUM[chIdx] },
        chymicalWedding: { idx: cwIdx + 1, text: CHYMICAL_WEDDING[cwIdx] },
        sepherYetzirah: { idx: syIdx + 1, text: SEPHER_YETZIRAH[syIdx] },
        mutusLiber: { idx: mlIdx + 1, text: MUTUS_LIBER[mlIdx] },
        hallChapterMod: { idx: hallModIdx + 1, text: `Ch. ${hallModIdx + 1}: ${HALL_CHAPTERS[hallModIdx]} (Folio p. ${17 + 4 * (hallModIdx + 1)})` }
      },
      pdfProjection: {
        pdfPage,
        folioPage,
        charOffset,
        hallChapter,
        excerpt: verbatimExcerpt
      }
    };
  }

  // =========================================================================
  // 6. DA-13 3-GATE QUANTUM MIDDLEWARE
  // =========================================================================

  function analyzeQuantumPatterns(hashHex) {
    const pairs = [];
    for (let i = 0; i < hashHex.length; i += 2) pairs.push(hashHex.slice(i, i + 2));

    let foundation = 0, expansion = 0, mastery = 0, transcendence = 0;
    const namedHits = [];
    pairs.forEach((pair, pos) => {
      if (PATTERN_DICTIONARY[pair]) {
        namedHits.push({ pos, pair, meaning: PATTERN_DICTIONARY[pair] });
      }
      const val = parseInt(pair, 16);
      if (val < 64) foundation++;
      else if (val < 128) expansion++;
      else if (val < 192) mastery++;
      else transcendence++;
    });

    const hasDA13 = hashHex.includes("da") && hashHex.includes("13");
    const hasSuccess = ["fc", "cc", "65", "a7"].some(p => hashHex.includes(p));
    const hasCollab = ["19", "ae", "37", "aa"].some(p => hashHex.includes(p));

    return {
      pairs,
      namedHits,
      distribution: { foundation, expansion, mastery, transcendence },
      signatures: { hasDA13, hasSuccess, hasCollab }
    };
  }

  async function runThreeGates(seed, intent) {
    const scope = intent || "UNIVERSAL_SCOPE";
    const triHash = await sha256Hex(`TRIANGLE:${seed}:${scope}`);
    const eyeHash = await sha256Hex(`EYE:${seed}:${scope}`);
    const keyHash = await sha256Hex(`KEY:${seed}:${scope}`);

    const triPat = analyzeQuantumPatterns(triHash);
    const eyePat = analyzeQuantumPatterns(eyeHash);
    const keyPat = analyzeQuantumPatterns(keyHash);

    return [
      {
        gate: "GATE 1 · TRIANGLE",
        subtitle: "Threshold & Scope Clarity",
        hash: triHash,
        confidence: Math.min(100, Math.round(((triPat.distribution.foundation + triPat.namedHits.length) / 14) * 100)),
        analysis: triPat,
        summary: `Foundation band: ${triPat.distribution.foundation}/32 bytes · ${triPat.namedHits.length} dictionary signatures locked.`
      },
      {
        gate: "GATE 2 · EYE IN PYRAMID",
        subtitle: "Hidden Watcher & Pattern Asymmetry",
        hash: eyeHash,
        confidence: Math.min(100, Math.round(((eyePat.distribution.mastery + eyePat.namedHits.length) / 14) * 100)),
        analysis: eyePat,
        summary: `Mastery/Observation band: ${eyePat.distribution.mastery}/32 bytes · ${eyePat.namedHits.length} awareness vectors.`
      },
      {
        gate: "GATE 3 · KEY",
        subtitle: "External Unlock & Manifestation",
        hash: keyHash,
        confidence: Math.min(100, Math.round(((keyPat.distribution.transcendence + keyPat.namedHits.length) / 14) * 100)),
        analysis: keyPat,
        summary: `Transcendence band: ${keyPat.distribution.transcendence}/32 bytes · ${keyPat.signatures.hasSuccess ? "Material success hex signature active." : "Harmonic output stabilized."}`
      }
    ];
  }

  // =========================================================================
  // 7. ENGINE 3: HYBRID BOOK-CIPHER + DA-13^2 (169-SUBFOLD) PASS SYNTHESIZER
  // =========================================================================

  function rotl32(x, r) {
    const s = Number(r % 31n);
    const u = Number(x & 0xFFFFFFFFn) >>> 0;
    return BigInt((((u << s) | (u >>> (32 - s))) >>> 0));
  }

  async function runHybridBookCipher(pipeSeed, corpus) {
    const M = 1000000007n;
    const P = 15485863n;
    const KNUTH = 2654435761n;

    const norm = pipeSeed.toUpperCase().replace(/\s+/g, " ").trim();
    let letterStream = "";
    let sumLetters = 0n;
    let sumAwsv = 0n;
    let awsvStream = "";

    for (let i = 0; i < norm.length; i++) {
      const ch = norm[i];
      const code = norm.charCodeAt(i);
      let lcode = 98;
      if (ch >= "A" && ch <= "Z") lcode = code - 64;
      else if (ch === " ") lcode = 0;
      else if (ch === "|") lcode = 99;
      else if (ch >= "0" && ch <= "9") lcode = parseInt(ch, 10);
      letterStream += String(lcode).padStart(2, "0");
      sumLetters += BigInt(lcode);
      const weighted = BigInt(code) * BigInt(i + 1);
      sumAwsv += weighted;
      awsvStream += weighted.toString();
    }

    const D0 = (sumLetters + sumAwsv) % M;
    const combinedDigits = (letterStream + awsvStream).replace(/[^0-9]/g, "");

    // Slice into 9-digit blocks
    const blocks = [];
    for (let i = 0; i < combinedDigits.length; i += 9) {
      const chunk = combinedDigits.slice(i, i + 9).padStart(9, "0");
      blocks.push(parseInt(chunk, 10));
    }

    // Extract 13 words from the 633-page PDF
    const totalPages = corpus && corpus.totalPages ? corpus.totalPages : 633;
    const extractedWords = [];
    for (let i = 0; i < Math.min(13, blocks.length); i++) {
      const B = blocks[i];
      const pIdx = Math.floor(B / 10000) % totalPages;
      const paraIdx = Math.floor(B / 100) % 100;
      const wordIdx = B % 100;
      let word = `TOKEN_${i + 1}`;
      if (corpus && corpus.pages && corpus.pages[pIdx]) {
        const paras = corpus.pages[pIdx].split(/\n+/).map(s => s.trim()).filter(Boolean);
        const para = paras[paraIdx % Math.max(1, paras.length)] || corpus.pages[pIdx];
        const words = para.split(/\s+/).map(w => w.replace(/^[^A-Za-z0-9]+|[^A-Za-z0-9]+$/g, "")).filter(Boolean);
        if (words.length > 0) word = words[wordIdx % words.length];
      }
      // Phase 4: Resonance Score R(w)
      const wUp = word.toUpperCase().replace(/[^A-Z]/g, "");
      let lSum = 0;
      for (const c of wUp) lSum += (c.charCodeAt(0) - 64);
      const R1 = BigInt(lSum % 37);
      const R2 = BigInt(word.length);
      const arch = /PISCES|FISH|WATER/.test(wUp) ? 11n : /ROSE|LIGHT|FIRE/.test(wUp) ? 7n : /ARCHITECT|PYRAMID|TEMPLE|MIND/.test(wUp) ? 13n : 3n;
      const Rw = (R1 * 13n + R2 * 7n + arch * 31n) % M;
      extractedWords.push({ index: i + 1, block: B, pdfPage: pIdx + 1, word, resonance: Number(Rw) });
    }

    // Phase 5 & 6: DA-13^2 Recursive Folding (13 segments x 13 subfolds = 169)
    const segments = [];
    let x = D0;
    const symCodes = ["MG", "FO", "SR", "ZZ"];
    let finalPass = "";

    for (let s = 1; s <= 13; s++) {
      const wRes = extractedWords[(s - 1) % Math.max(1, extractedWords.length)]?.resonance || 13;
      let subX = (x + BigInt(wRes)) % M;
      for (let k = 1; k <= 13; k++) {
        const kBig = BigInt(s * 13 + k);
        const x1 = (subX * (P + kBig)) % M;
        const r = rotl32(subX, kBig);
        const x2 = (x1 ^ r) % M;
        const x3 = (x2 + ((x2 * KNUTH) >> 16n)) % M;
        subX = x3;
      }
      x = subX;
      const b36 = Number(subX % 2176782336n).toString(36).toUpperCase().padStart(6, "0");
      const sym = symCodes[Number(subX % 4n)];
      segments.push({ segment: s, foldedVal: Number(subX), token: b36 + sym });
      finalPass += b36 + sym;
    }

    finalPass = finalPass.slice(0, 128);
    const hPass = await sha256Hex(finalPass);

    return {
      normalizedSeed: norm,
      D0: Number(D0),
      blockCount: blocks.length,
      extractedWords,
      segments,
      finalPass,
      hPass
    };
  }

  // =========================================================================
  // 8. FULL MASTER PIPELINE
  // =========================================================================

  async function runFullAnalysis(input, onProgress) {
    const corpus = global.SECRET_TEACHINGS_CORPUS || null;
    const name = (input.name || "Initiate").trim();
    const birthDate = (input.birthDate || "1996-03-06").trim();
    const birthTime = (input.birthTime || "17:46").trim();
    const location = (input.location || "Phoenix, AZ").trim();
    const intent = (input.intent || "").trim();

    // Canonical Seeds
    const canonicalSeedA = `${name} \u2013 ${birthDate}T${birthTime} ${location}`;
    const canonicalSeedB = `${name} - ${birthDate}T${birthTime} ${location}`;
    const pipeSeed = `${name.toUpperCase()}|${birthDate}T${birthTime}:00|${location.toUpperCase()}`;

    const emit = async (stage, detail, delayMs = 110) => {
      if (typeof onProgress === "function") onProgress(stage, detail);
      if (delayMs > 0) await new Promise(r => setTimeout(r, delayMs));
    };

    await emit("STAGE 1 // NORMALIZING CANONICAL SEED & EXTRACTING GEMATRIA / ASTROLOGY", { canonicalSeedA, canonicalSeedB, pipeSeed }, 180);
    const gemNum = computeGematriaAndNumerology(name, birthDate);
    const astro = computeAstrology(birthDate, birthTime, location);

    // Chain A: 13-Layer Hex-Chained SHA-256 Cascade
    const layersA = [];
    let curHexA = await sha256Hex(canonicalSeedA);
    for (let i = 1; i <= 13; i++) {
      const layerObj = analyzeLayer(i, curHexA, corpus);
      layersA.push(layerObj);
      await emit(`STAGE 2 // RECURSIVE SHA-256 CASCADE [L${String(i).padStart(2, "0")}/13]`, { layer: layerObj }, 95);
      if (i < 13) curHexA = await sha256Hex(curHexA);
    }

    // Chain B: 13-Layer Raw-32-Byte Digest Chaining (Gallica / Binary Cascade)
    const layersB = [];
    let curBytesB = await sha256Bytes(utf8Bytes(canonicalSeedB));
    for (let i = 1; i <= 13; i++) {
      const hexB = bytesToHex(curBytesB);
      layersB.push({ layer: i, label: `L${i}`, hash: hexB, tarot: MAJOR_ARCANA[curBytesB.reduce((a, b) => a + b, 0) % 22].name });
      if (i < 13) curBytesB = await sha256Bytes(curBytesB);
    }

    await emit("STAGE 3 // ENGAGING DA-13 3-GATE QUANTUM MIDDLEWARE (TRIANGLE -> EYE -> KEY)", {}, 180);
    const gates = await runThreeGates(canonicalSeedA, intent);

    await emit("STAGE 4 // PROJECTING 633-PAGE CORPUS & 5-CORPUS HERMETIC ALIGNMENT", {}, 180);
    // Compute repeated Tarot motifs & elemental tallies
    const tarotCounts = {};
    const elemCounts = { Fire: 0, Water: 0, Air: 0, Earth: 0 };
    layersA.forEach(l => {
      tarotCounts[l.tarot.name] = (tarotCounts[l.tarot.name] || 0) + 1;
      elemCounts[l.element] = (elemCounts[l.element] || 0) + 1;
    });
    const repeatedTarot = Object.entries(tarotCounts).filter(([, c]) => c > 1).sort((a, b) => b[1] - a[1]);
    const dominantElement = Object.entries(elemCounts).sort((a, b) => b[1] - a[1])[0][0];

    await emit("STAGE 5 // SYNTHESIZING HYBRID BOOK-CIPHER & DA-13^2 (169-SUBFOLD) PASS", {}, 180);
    const hybridCipher = await runHybridBookCipher(pipeSeed, corpus);

    const result = {
      generatedAt: new Date().toISOString(),
      input: { name, birthDate, birthTime, location, intent },
      seeds: { canonicalSeedA, canonicalSeedB, pipeSeed },
      corpusMeta: corpus ? { title: corpus.title, sha256: corpus.sha256, totalPages: corpus.totalPages } : null,
      gematriaAndNumerology: gemNum,
      astrology: astro,
      layersA,
      layersB,
      synthesis: {
        repeatedTarot,
        elemCounts,
        dominantElement,
        l1Anchor: layersA[0],
        l3Initiation: layersA[2],
        l10Transmutation: layersA[9],
        l13TerminalSeal: layersA[12]
      },
      gates,
      hybridCipher
    };

    await emit("STAGE 6 // DOSSIER COMPILED — READY FOR INSPECTION & EXPORT", { complete: true }, 120);
    return result;
  }

  // Interactive 633-Page Corpus Search
  function searchCorpus(query, maxResults = 25) {
    const corpus = global.SECRET_TEACHINGS_CORPUS;
    if (!corpus || !corpus.pages || !query || query.trim().length < 2) return [];
    const q = query.trim().toLowerCase();
    const hits = [];
    for (let i = 0; i < corpus.pages.length; i++) {
      const txt = corpus.pages[i];
      const idx = txt.toLowerCase().indexOf(q);
      if (idx !== -1) {
        const start = Math.max(0, idx - 80);
        const end = Math.min(txt.length, idx + q.length + 140);
        const folio = corpus.folioMap ? corpus.folioMap[i] : 1;
        hits.push({
          pdfPage: i + 1,
          folioPage: folio,
          chapter: folioToHallChapter(folio),
          snippet: txt.slice(start, end).replace(/\s+/g, " ").trim()
        });
        if (hits.length >= maxResults) break;
      }
    }
    return hits;
  }

  global.DA13Engine = {
    MAJOR_ARCANA,
    HALL_CHAPTERS,
    runFullAnalysis,
    searchCorpus
  };
})(window);
