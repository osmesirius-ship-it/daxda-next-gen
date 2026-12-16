# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
Part 1 of the 32-Crystal Solid-State Physics & Mineralogy Compendium (CRYS-01 .. CRYS-16).
Covers Piezoelectric, Pyroelectric, Birefringent, Luminescent Minerals & Photovoltaic/LED Semiconductors.
"""

from __future__ import annotations
from typing import Any, Dict, List

CRYSTALS_PART1: List[Dict[str, Any]] = [
    {
        "id": "CRYS-01",
        "name": "Alpha-Quartz",
        "formula": "SiO2",
        "system": "Trigonal",
        "space_group": "P3_121 / P3_221 (Point Group 32)",
        "category": "Piezoelectric Harvester & Frequency Reference",
        "accent": "#38bdf8",
        "bandgap_eV": 9.0,
        "sigma_S_m": "1e-16 (Ultra-Insulator)",
        "kappa_W_mK": 10.7,
        "eps_r": 4.5,
        "density": 2.65,
        "mohs": 7.0,
        "mode": "piezoelectric",
        "params": {"d33_pC_N": 2.3},
        "growth": "Natural hydrothermal veins; synthetic steel autoclaves (350–400 °C, 1,200 bar alkaline solution)",
        "what_it_is": [
            "Alpha-quartz (SiO2) is the room-temperature crystalline polymorph of silicon dioxide, built from a continuous three-dimensional framework of corner-sharing [SiO4] tetrahedra arranged in chiral left- or right-handed helices along its optical c-axis. Unlike ordinary window glass—which has the exact same SiO2 formula frozen into an amorphous tangle—crystalline alpha-quartz locks every atom into trigonal point group 32, a non-centrosymmetric geometry lacking inversion symmetry.",
            "Below its 573 °C Curie transition into higher-symmetry beta-quartz, squeezing or shearing alpha-quartz along its polar mechanical axes displaces silicon cations (+4) relative to oxygen cages (-2), generating an immediate macroscopic voltage across opposite faces. Because quartz contains zero grain boundaries as a single crystal and resists chemical weathering (Mohs 7.0), it serves as the universal reference crystal of solid-state physics.",
            "Modern aerospace and telecommunications systems rely on defect-free synthetic quartz boules grown over several weeks inside pressurized hydrothermal autoclaves and sliced at precise crystallographic angles—most famously the temperature-compensated AT-cut (35°15')—so frequency drift across hot and cold extremes stays below parts per million."
        ],
        "how_it_conducts": [
            "Electronic & Ionic Conduction (9.0 eV Insulator): Pure alpha-quartz has an enormous 9.0 eV forbidden bandgap, leaving virtually zero free electrons in its conduction band at 300 K (DC conductivity ~10^-16 S/m). That extreme insulation is vital: if quartz leaked free electrons, any piezoelectric charge generated on its faces would short-circuit internally before doing external work! Only at elevated temperatures (>300 °C) do trace interstitial Li+ or Na+ ions hop along open c-axis structural tunnels.",
            "AC Bound-Dipole Displacement & Mechanical Resonance: Under radio-frequency AC voltage, bound charges oscillate elastically inside each tetrahedron. Coupled to acoustic standing waves, a quartz resonator achieves Quality factors (Q) between 100,000 and 2,000,000—acting like an ultra-low-friction electrical pendulum.",
            "Phonon Heat & Deep-UV Photon Conduction: Stiff covalent Si-O bonds carry heat anisotropically (~10.7 W/m·K along c, ~6.2 W/m·K perpendicular) and transmit light cleanly from vacuum ultraviolet (~138 nm) to mid-infrared (~3,500 nm)."
        ],
        "energy_and_light": [
            "High-Voltage Impulse Harvesting: Because quartz pairs modest charge sensitivity (d_33 = 2.3 pC/N) with very low dielectric permittivity (eps_r = 4.5), its voltage constant is remarkably high (g_33 = 0.0578 V·m/N). A 10 MPa hammer strike on a 2 mm crystal produces a >1,150 V open-circuit pulse—powering batteryless gas igniters, impact fuses, and high-pressure engine combustion sensors.",
            "Triboluminescence & Precision Polarization Optics: Striking or fracturing quartz in darkness produces visible orange-white triboluminescent flashes as kilovolt fracture potentials excite trapped nitrogen and broken surface bonds. Optically, crystalline quartz waveplates control laser polarization states without absorbing high-power UV beams.",
            "Overall Function: Master clock oscillator stabilizing almost every computer, GPS satellite, and deep-space radio transceiver built by humanity."
        ],
    },
    {
        "id": "CRYS-02",
        "name": "Tourmaline (Elbaite / Schorl)",
        "formula": "Na(Li,Al)3Al6(BO3)3Si6O18(OH)4",
        "system": "Trigonal",
        "space_group": "R3m (Polar Point Group 3m)",
        "category": "Natural Pyroelectric Thermal-Swing & Hydrostatic Pressure Sensor",
        "accent": "#14b8a6",
        "bandgap_eV": 4.2,
        "sigma_S_m": "1e-13 (Polar Insulator; Fe2+/Fe3+ polaron hopping in Schorl)",
        "kappa_W_mK": 4.8,
        "eps_r": 7.1,
        "density": 3.10,
        "mohs": 7.5,
        "mode": "pyroelectric_nonlinear_optic",
        "params": {"pyro_uC_m2K": 4.0},
        "growth": "Granitic pegmatites & metamorphic veins (natural single crystals used directly in blast gauges)",
        "what_it_is": [
            "Tourmaline is a complex ring-silicate (cyclosilicate) mineral built around six-membered [Si6O18]12- rings linked by planar [BO3]3- boron triangles and octahedral aluminum, lithium, magnesium, or iron chains. Crucially, every [Si6O18] ring and tetrahedral apex in tourmaline points in the *exact same direction* along its c-axis (polar point group 3m), giving the crystal two physically and chemically distinct ends (hemimorphism).",
            "In 18th-century Europe, Dutch traders noticed that tourmaline gems dropped into hot fireplace ashes first attracted and then repelled ash particles as they warmed— calling it the 'Ceylon Magnet.' In 1880, Pierre and Jacques Curie used tourmaline alongside quartz to prove the laws of piezoelectricity and pyroelectricity.",
            "Unlike alpha-quartz—which produces zero net charge under uniform all-sided (hydrostatic) fluid pressure because its three lateral axes cancel out—tourmaline's single uncompensated polar c-axis responds directly to pure hydrostatic shockwaves!"
        ],
        "how_it_conducts": [
            "Wide-Gap Insulator vs. Small-Polaron Hopping: Lithium-rich gem elbaite is a clean electrical insulator (~10^-13 S/m, E_g ~ 4.2 eV). In black iron-rich schorl, thermally activated electrons hop between adjacent Fe2+ and Fe3+ octahedral sites ('small-polaron hopping'), raising high-temperature conductivity along chains while remaining insulating enough at room temperature to hold surface dipole charges.",
            "Permanent Spontaneous Dipole & Pyroelectric Current: Because its c-axis has no mirror plane perpendicular to it, heating or cooling tourmaline changes bond lengths asymmetrically, driving a measurable pyroelectric current J = p * (dT/dt) between its +c (analogous) and -c (antilogous) faces.",
            "Strong Dichroism (Anisotropic Photon Absorption): Iron and manganese d-d charge-transfer bands absorb light polarized parallel to the c-axis far more strongly than light polarized perpendicular to it—making a natural tourmaline slab a rugged linear polarizer!"
        ],
        "energy_and_light": [
            "Extreme Shockwave & Deep-Ocean Pressure Transduction: Because tourmaline survives gigapascal blast pressures and responds directly to uniform hydrostatic compression without needing an air-backed diaphragm, sliced tourmaline discs remain a gold-standard transducer for underwater sonar blast calibration and supersonic shock-tube diagnostics.",
            "Thermal-Fluctuation Micro-Harvesting & Infrared Sensing: Under rapid temperature swings (dT/dt), thin tourmaline plates generate high-impedance voltage signals used in passive infrared (PIR) thermal detectors and experimental waste-heat cycle harvesters.",
            "Thermodynamic Grounding Note: Commercial myths claiming stagnant tourmaline beads emit 'perpetual negative ions' at constant room temperature violate Gauss's law and energy conservation—tourmaline generates free surface potential *only* while temperature (dT/dt) or stress (d_sigma/dt) is actively changing!"
        ],
    },
    {
        "id": "CRYS-03",
        "name": "Rochelle Salt (Potassium Sodium Tartrate)",
        "formula": "KNaC4H4O6 · 4H2O",
        "system": "Orthorhombic / Monoclinic",
        "space_group": "P2_1 (Ferroelectric Phase -18 °C to +24 °C)",
        "category": "Historic Giant-Coupling Bio-Organic Piezoelectric & Sonar Transducer",
        "accent": "#93c5fd",
        "bandgap_eV": 4.9,
        "sigma_S_m": "1e-11 (Hydrated Ionic-Hydrogen-Bond Insulator)",
        "kappa_W_mK": 0.9,
        "eps_r": 350.0,
        "density": 1.79,
        "mohs": 2.5,
        "mode": "piezoelectric",
        "params": {"d33_pC_N": 275.0},
        "growth": "Low-temperature aqueous solution crystallization from cream of tartar + sodium carbonate (20–40 °C)",
        "what_it_is": [
            "Rochelle salt (potassium sodium L-tartrate tetrahydrate), first synthesized around 1675 by apothecary Pierre Seignette in La Rochelle, France, holds a unique place in physics: in 1920, Joseph Valasek discovered **ferroelectricity** in Rochelle salt—decades before ceramic perovskites like BaTiO3 were ever known!",
            "Its crystal lattice links chiral organic tartrate anions, K+ and Na+ cations, and four structural water molecules per formula unit via a delicate three-dimensional hydrogen-bond network. Uniquely among crystals, Rochelle salt has *two* Curie points: it is ferroelectric only inside a narrow room-temperature window between -18 °C and +24 °C!",
            "Because anyone can grow centimeter-sized single crystals of Rochelle salt on a classroom lab bench from kitchen-safe ingredients in 48 hours, it remains the single greatest educational crystal for demonstrating real mechanical-to-electrical energy conversion."
        ],
        "how_it_conducts": [
            "Proton/Hydrogen-Bond Dipole Reorientation: DC electronic conductivity is negligible (~10^-11 S/m), though surface humidity can create thin ionic leakage films if unsealed. Inside the ferroelectric window (-18 °C to +24 °C), cooperative ordering of hydroxyl (-OH) and water hydrogen bonds produces a switchable spontaneous polarization along the a-axis and drives relative permittivity up to eps_r ~ 350–1,000+ near the Curie transitions.",
            "Low Phonon Thermal Conductivity (~0.9 W/m·K): Heavy hydrated unit cells and soft hydrogen bonds scatter acoustic phonons strongly, giving glass-like low thermal conduction and low mechanical acoustic impedance—which actually matches water and air far better than dense ceramics!",
            "Fragility Envelope: Above 55 °C, Rochelle salt loses crystallization water and decomposes, defining its strict low-temperature operating boundary."
        ],
        "energy_and_light": [
            "High-Output Acoustic & Tactile Energy Harvesting: With an effective shear/longitudinal piezoelectric sensitivity around ~275 pC/N (more than 100x higher than quartz!), tapping a home-grown Rochelle salt crystal lights a low-current neon indicator or high-efficiency LED flash directly! Historically, Rochelle salt powered millions of crystal phonograph pickups, early crystal microphones, and World War I/II submarine acoustic hydrophones.",
            "Biodegradable Green Piezoelectrics: Modern soft-robotics researchers are revisiting Rochelle salt and related amino-acid crystals (like beta-glycine) as 100% non-toxic, lead-free, biodegradable mechanical energy harvesters for temporary environmental and medical sensors.",
            "Overall Function: The foundational proof-of-concept ferroelectric crystal and high-sensitivity low-frequency acoustic harvester."
        ],
    },
    {
        "id": "CRYS-04",
        "name": "Fluorite & Topaz",
        "formula": "CaF2 (Fluorite) / Al2SiO4(F,OH)2 (Topaz)",
        "system": "Cubic (Fluorite) & Orthorhombic (Topaz)",
        "space_group": "Fm-3m (Fluorite) / Pbnm (Topaz)",
        "category": "Deep-UV Excimer Laser Optics, Fluorescence Origin & Thermoluminescent Radiation Dosimetry",
        "accent": "#a855f7",
        "bandgap_eV": 12.1,
        "sigma_S_m": "1e-15 (Ionic Insulator; F- anti-Frenkel ion conduction > 500 °C)",
        "kappa_W_mK": 9.7,
        "eps_r": 6.8,
        "density": 3.18,
        "mohs": 4.0,
        "mode": "scintillator",
        "params": {"light_yield_photons_per_MeV": 24000, "decay_time_ns": 900.0, "emission_peak_nm": 435.0},
        "growth": "Bridgman-Stockbarger vacuum furnace growth for ultra-pure CaF2 laser lenses",
        "what_it_is": [
            "Calcium fluoride (CaF2, Fluorite) crystallizes in the eponymous cubic fluorite structure (space group Fm-3m), where Ca2+ ions occupy a face-centered cubic array and F- ions fill every tetrahedral interstitial site. Paired alongside orthorhombic fluorine-bearing Topaz, Fluorite literally gave physics the word **fluorescence** in 1852 when George Gabriel Stokes observed natural rare-earth-bearing fluorite glowing vivid blue under invisible solar ultraviolet rays!",
            "Because fluorine is the most electronegative element in the periodic table, it holds its valence electrons extraordinarily tightly—giving pure CaF2 one of the largest electronic bandgaps of any bulk crystal known (~12.1 eV!).",
            "Paired with ultra-low refractive index dispersion (high Abbe number), synthetic single-crystal CaF2 lenses focus multiple colors of light to the exact same focal plane ('apochromatic' space telescope lenses) and survive intense 193 nm ArF / 157 nm F2 semiconductor lithography lasers that turn ordinary glass black."
        ],
        "how_it_conducts": [
            "Record 12.1 eV Electronic Insulation: At room temperature, CaF2 has zero electronic conduction (~10^-15 S/m) and transmits electromagnetic waves across a breathtaking span from 125 nm vacuum ultraviolet out to 9,000 nm infrared!",
            "High-Temperature Superionic Fluoride Hopping: Above ~500–850 °C, the fluorite lattice exhibits a remarkable 'sublattice melting' transition: Ca2+ cages remain rigid solid crystals while F- anions hop rapidly between tetrahedral and empty octahedral sites via anti-Frenkel defects—acting as a pure solid-state fluoride-ion conductor!",
            "Deep Electron Trap Storage: Doping CaF2 with Europium (CaF2:Eu) creates a bright 435 nm scintillator, while doping with Dysprosium or Manganese (CaF2:Dy, TLD-200) creates deep metastable electron traps that hold radiation-excited electrons safely locked for months at room temperature."
        ],
        "energy_and_light": [
            "Thermoluminescent Radiation Energy Readout (Space Dosimeters): When astronauts wear passive CaF2:Dy crystal badges (`TLD`s), cosmic rays pump electrons into deep crystal traps—storing a tiny fraction of absorbed radiation energy invisibly. Months later, heating the crystal to ~250 °C in a reader releases those trapped electrons to recombine as a bright glow curve whose total photon count measures the astronaut's exact cumulative radiation dose!",
            "Eu-Doped Beta/X-Ray Scintillation & Upconversion Lasers: CaF2:Eu yields ~24,000 blue photons per MeV with low Z_eff = 16.5 (minimizing electron backscattering for beta-particle spectroscopy), while Yb/Er-doped CaF2 lasers deliver high-power infrared beams with minimal thermal lensing.",
            "Overall Function: Champion vacuum-UV optical window, apochromatic space-telescope crystal, and passive thermoluminescent radiation memory."
        ],
    },
    {
        "id": "CRYS-05",
        "name": "Calcite (Iceland Spar)",
        "formula": "CaCO3",
        "system": "Trigonal",
        "space_group": "R-3c (Point Group -3m)",
        "category": "Extreme Optical Birefringence, Laser Beam Splitting & Quantum Polarization Routing",
        "accent": "#cbd5e1",
        "bandgap_eV": 6.0,
        "sigma_S_m": "1e-14 (Ionic-Covalent Carbonate Insulator)",
        "kappa_W_mK": 3.6,
        "eps_r": 8.2,
        "density": 2.71,
        "mohs": 3.0,
        "mode": "pyroelectric_nonlinear_optic",
        "params": {"pyro_uC_m2K": 0.0, "birefringence_dn": 0.172},
        "growth": "Optical-grade natural hydrothermal rhombohedra & flux/hydrothermal crystal growth",
        "what_it_is": [
            "Calcite (CaCO3)—famous in its transparent cleavage rhombohedron form as 'Iceland Spar'—consists of alternating layers of Ca2+ cations and flat, triangular [CO3]2- carbonate groups all lying strictly parallel to one plane perpendicular to the crystal's trigonal c-axis. In 1669, Rasmus Bartholin looked through Iceland Spar at printed letters and saw **two separate images**—discovering optical birefringence and paving the way for Christiaan Huygens' wave theory of light!",
            "Because calcite's space group (R-3c) possesses a center of inversion symmetry, bulk calcite is neither piezoelectric nor pyroelectric. Instead, its extreme structural anisotropy between the flat carbonate planes and the perpendicular axis produces one of the largest natural optical birefringences across the UV-to-near-IR spectrum (Delta_n = n_o - n_e = 1.658 - 1.486 = 0.172 at 590 nm!).",
            "Even biological organisms exploit calcite's crystal optics: ancient trilobites evolved compound eye lenses made of c-axis-aligned single-crystal calcite to eliminate spherical aberration underwater!"
        ],
        "how_it_conducts": [
            "Insulating Ionic-Covalent Lattice (E_g = 6.0 eV): Electrons remain tightly localized on the planar sp2-hybridized [CO3]2- molecular anions (DC conductivity ~10^-14 S/m), transmitting light cleanly from 215 nm UV to 2,300 nm near-IR.",
            "Anisotropic Electromagnetic Wave Propagation: Electric fields oscillating *inside* the flat carbonate triangle plane strongly polarize the pi-electron clouds, slowing the 'ordinary ray' down to refractive index n_o = 1.658. Electric fields oscillating *perpendicular* to the triangles barely polarize them, letting the 'extraordinary ray' race faster at n_e = 1.486!",
            "Phonon Anisotropy & Stimulated Raman Scattering: Internal symmetric stretching vibrations of [CO3]2- at 1,086 cm^-1 couple strongly to intense laser fields while bulk heat conducts modestly (~3.6 W/m·K)."
        ],
        "energy_and_light": [
            "High-Extinction Laser Polarizers & Optical Switches (Glan-Taylor & Wollaston Prisms): By cutting two calcite prisms with a thin air gap at an angle where the slower ordinary ray suffers total internal reflection while the extraordinary ray transmits, Glan-Taylor calcite polarizers achieve polarization purity exceeding 100,000 : 1—essential for Q-switching high-energy lasers and routing single photons in quantum optical computers!",
            "Stimulated Raman Laser Wavelength Shifting: Intense pulsed lasers focused into calcite excite coherent carbonate lattice vibrations that shift laser light to new Stokes/anti-Stokes wavelengths.",
            "Overall Function: Passive lossless polarization router, beam splitter, and foundational crystal of wave and quantum optics."
        ],
    },
    {
        "id": "CRYS-06",
        "name": "PZT & Barium Titanate (Perovskite Piezoceramics)",
        "formula": "Pb[Zr_xTi_(1-x)]O3 / BaTiO3",
        "system": "Tetragonal / Rhombohedral",
        "space_group": "P4mm / R3m (Polar Point Group 4mm)",
        "category": "High-Density Mechanical Vibration Harvesting & Ultrasonic Acoustic Arrays",
        "accent": "#f59e0b",
        "bandgap_eV": 3.2,
        "sigma_S_m": "1e-11 (High-k Ferroelectric Dielectric)",
        "kappa_W_mK": 1.8,
        "eps_r": 1700.0,
        "density": 7.60,
        "mohs": 6.0,
        "mode": "piezoelectric",
        "params": {"d33_pC_N": 450.0},
        "growth": "Solid-state oxide sintering at 1,250 °C + high-field DC corona/oil poling; BaTiO3 top-seeded flux growth",
        "what_it_is": [
            "Barium Titanate (BaTiO3) and Lead Zirconate Titanate (PZT) belong to the classic ABX3 oxide perovskite family. Above their Curie temperatures (~120 °C for BaTiO3, ~350 °C for PZT), the unit cell is a centrosymmetric cube; cooling below Tc elongates one axis by ~1%, locking the central Ti4+/Zr4+ cation off-center inside its oxygen octahedron to create a strong, electrically switchable electric dipole.",
            "Tuning PZT to a 52% Zr / 48% Ti ratio places the crystal right on a 'Morphotropic Phase Boundary' (MPB) where tetragonal (6 dipole directions) and rhombohedral (8 dipole directions) symmetries coexist—making dipole rotation under tiny mechanical stress effortlessly responsive (d_33 ~ 450 pC/N)!",
            "For lead-free biomedical and crew-wearable devices (`USSA-401`), BaTiO3 and Potassium Sodium Niobate (KNN) provide strong, biocompatible ferroelectric response."
        ],
        "how_it_conducts": [
            "Colossal Dielectric Permittivity (eps_r ~ 1,700): Wide-bandgap (~3.2 eV) PZT blocks steady DC current (~10^-11 S/m), acting instead as a super-dense capacitor (driving multilayer ceramic capacitors, `MLCC`s, in every circuit board on Earth using BaTiO3!).",
            "Ferroelastic Domain-Wall Motion: Mechanical compression tilts 90° ferroelastic domain walls AND stretches unit-cell dipoles simultaneously, converting 50–75% of mechanical strain energy directly into electrical capacitor energy per cycle.",
            "Thermal Insulation (~1.8 W/m·K): Heavy cations (Pb, Ba, Zr) and domain boundaries scatter phonons, keeping thermal conductivity low—so high-duty ultrasonic transducers require active heat-sinking to avoid depolarizing near Tc."
        ],
        "energy_and_light": [
            "Milliwatt Structural Vibration Energy Harvesting: Under a 10 MPa cyclic load, a 2 mm PZT element generates a convenient ~60 V AC output and ~6.73 mJ/cm^3 energy density (>5x quartz!), easily stepped down by a low-loss rectifier to power batteryless wireless strain/temperature nodes on rocket fairings, bridges, and helicopters.",
            "Ultrasonic Haptic (`pMUT`) & Precision Mirror Actuation: Driven in reverse, PZT stacks position space-telescope mirrors to picometer accuracy to cancel jitter and project mid-air ultrasonic tactile cues (`USSA-402`).",
            "Overall Function: Workhorse mechanical-to-electrical vibration harvester, sonar projector, and nanopositioning actuator."
        ],
    },
    {
        "id": "CRYS-07",
        "name": "PMN-PT Relaxor Ferroelectric Single Crystal",
        "formula": "(1-x)Pb(Mg_1/3Nb_2/3)O3 - xPbTiO3",
        "system": "Rhombohedral / Monoclinic",
        "space_group": "R3m / Cm (Domain-Engineered Single Crystal)",
        "category": "Ultra-Giant Piezoelectric Energy Harvesting (>90% Electromechanical Coupling)",
        "accent": "#fb923c",
        "bandgap_eV": 3.3,
        "sigma_S_m": "1e-11 (Relaxor Dielectric Insulator)",
        "kappa_W_mK": 1.3,
        "eps_r": 5000.0,
        "density": 8.10,
        "mohs": 5.0,
        "mode": "piezoelectric",
        "params": {"d33_pC_N": 1800.0},
        "growth": "Modified Bridgman high-temperature single-crystal boule growth in sealed platinum crucibles",
        "what_it_is": [
            "Whereas conventional PZT can only be sintered as a random-grain ceramic, Lead Magnesium Niobate–Lead Titanate (PMN-PT, typically 68% PMN / 32% PT) can be grown as large, transparent centimeter-scale **single crystals** by the Bridgman method. Inside the lattice, nanoscale 'polar nanoregions' (PNRs) formed by disordered Mg2+ and Nb5+ cations respond like microscopic liquid-like compass needles inside a solid crystal!",
            "When poled along the crystallographic [001] cube edge rather than the [111] polar diagonal ('domain engineering'), four equivalent rhombohedral dipole variants form a frustration-free herringbone pattern that rotates smoothly without domain-wall hysteresis.",
            "The result stunned materials science in the late 1990s: piezoelectric charge constants soared past d_33 = 1,500–2,500 pC/N (nearly 1,000x alpha-quartz!) with electromechanical coupling k_33 > 0.92!"
        ],
        "how_it_conducts": [
            "Giant Relaxor Permittivity (eps_r ~ 5,000–7,000): PMN-PT is a 3.3 eV wide-bandgap insulator (~10^-11 S/m) whose polar nanoregions give it colossal AC capacitance, delivering relatively high charge currents at moderate, electronics-friendly voltages (~20–30 V).",
            "Polarization-Rotation Mechanism: Instead of stretching stiff chemical bonds, mechanical stress simply rotates the [111] polarization vector toward [001] through a low-energy monoclinic bridge phase—explaining why >90% of mechanical work turns straight into electricity with minimal heat!",
            "Lower Depoling Temperature Boundary (~85–130 °C): Because the phase boundary is delicate, standard PMN-PT must stay below ~90 °C (though newer ternary PIN-PMN-PT single crystals push safe operation up to ~180 °C)."
        ],
        "energy_and_light": [
            "Champion Low-Frequency Biomechanical & Ocean/Space Harvester: At 10 MPa stress, PMN-PT reaches an extraordinary ~14.6 mJ/cm^3 harvested electrical energy density—powering experimental leadless cardiac pacemakers from heartbeat motion alone and ultra-sensitive deep-sea / icy-moon hydrophones capable of hearing sub-millipascals of ice cracking on Europa!",
            "Broadband Medical Phased-Array Ultrasound Imaging: Replacing ceramic PZT with single-crystal PMN-PT doubled bandwidth and penetration depth in modern hospital echocardiography probes.",
            "Overall Function: Highest-known bulk electromechanical conversion efficiency (>90%) of any man-made crystal."
        ],
    },
    {
        "id": "CRYS-08",
        "name": "Zinc Sulfide (Sphalerite & Wurtzite ZnS:Cu,Mn)",
        "formula": "ZnS : Cu+, Mn2+",
        "system": "Cubic (Sphalerite) & Hexagonal (Wurtzite)",
        "space_group": "F-43m (Sphalerite) / P6_3mc (Wurtzite)",
        "category": "AC Electroluminescence, Stress-Glow Mechanoluminescence & Alpha-Particle Scintillation",
        "accent": "#4ade80",
        "bandgap_eV": 3.68,
        "sigma_S_m": "1e-8 (Wide-Gap II-VI Semiconductor; high-field hot-electron impact)",
        "kappa_W_mK": 27.0,
        "eps_r": 8.9,
        "density": 4.09,
        "mohs": 4.0,
        "mode": "electroluminescent_semiconductor",
        "params": {"wall_plug_efficiency_pct": 12.0},
        "growth": "Chemical Vapor Deposition (CVD) infrared domes; doped phosphor firing at 1,050 °C",
        "what_it_is": [
            "Zinc Sulfide (ZnS) is the prototype polymorphic II-VI compound crystal, occurring naturally in two iconic structures that gave their names to entire crystal families: low-temperature cubic **Sphalerite** ('zincblende', space group F-43m) and high-temperature hexagonal **Wurtzite** (space group P6_3mc). Both lack a center of inversion symmetry!",
            "In 1903, William Crookes and Ernest Rutherford watched individual alpha particles from radium strike a ZnS:Ag crystal screen under a magnifying lens—counting tiny individual green sparks of light ('spinthariscope') that proved the existence of the atomic nucleus!",
            "In 1936, Georges Destriau suspended Cu-doped ZnS microcrystals in an insulating dielectric between two electrodes, applied AC voltage, and discovered solid-state **powder electroluminescence**—the glowing pale-green instrument panels inside Apollo Lunar Module cockpits!"
        ],
        "how_it_conducts": [
            "High-Field Hot-Electron Ballistic Acceleration: Unlike a low-voltage GaN p-n LED, AC electroluminescent ZnS:Cu,Mn works by avalanche/tunnel injection from tiny conducting Cu_xS needle precipitates inside the insulating 3.68 eV ZnS crystal: high AC fields (~10^6 V/m) accelerate 'hot electrons' fast enough to impact-excite Mn2+ (585 nm orange-gold) or Cu/Al (520 nm green-cyan) luminescent centers!",
            "Piezoelectric-Induced Mechanoluminescence: In non-centrosymmetric wurtzite ZnS:Mn, squeezing or scratching the crystal generates local internal piezoelectric fields strong enough to detrap electrons right onto Mn2+ ions—producing bright, repeatable orange flashes proportional to mechanical force with **zero wires or batteries attached**!",
            "Broad Infrared Photon Window: Undoped CVD ZnS transmits cleanly from 400 nm out to 12,000 nm thermal infrared (~27 W/m·K thermal conductivity), serving as rugged thermal-imaging windows on supersonic aircraft."
        ],
        "energy_and_light": [
            "Apollo-Heritage Ultra-Reliable Electroluminescent Panels & Stress-Sensing Skins: While lower in efficiency (~5–12%) than modern GaN LEDs, flexible ZnS EL strips produce uniform, glare-free, zero-heat cockpit backlighting immune to catastrophic point failure. Meanwhile, ZnS:Mn mechanoluminescent crystal coatings act as batteryless optical strain gauges—glowing on camera wherever a pressurized habitat hull experiences impact or fatigue cracks!",
            "Alpha-Particle & Fast-Neutron Scintillation (ZnS:Ag): Silver-doped ZnS yields an enormous ~50,000+ blue photons per MeV for heavy alpha particles while barely responding to background gamma rays—ideal for selective radon and nuclear contamination detectors.",
            "Overall Function: Multi-stimulus 'chameleon glow crystal' converting AC fields, mechanical stress, or alpha particles directly into visible light."
        ],
    },
    {
        "id": "CRYS-09",
        "name": "Monocrystalline Silicon",
        "formula": "Si",
        "system": "Cubic",
        "space_group": "Fd-3m (Diamond Cubic, Point Group m-3m)",
        "category": "Spacecraft Photovoltaic Solar Backbone & Integrated Silicon Photonics",
        "accent": "#6366f1",
        "bandgap_eV": 1.12,
        "sigma_S_m": "1e-4 intrinsic -> 1e4+ doped (n-P / p-B)",
        "kappa_W_mK": 148.0,
        "eps_r": 11.7,
        "density": 2.33,
        "mohs": 6.5,
        "mode": "photovoltaic",
        "params": {"sq_limit_pct": 33.3, "practical_eff_pct": 26.8},
        "growth": "Czochralski (CZ) & Float-Zone (FZ) single-crystal pulling at 1,414 °C (99.9999999% 9N purity)",
        "what_it_is": [
            "Monocrystalline silicon locks pure elemental silicon into the centrosymmetric diamond-cubic lattice, where every atom forms four identical directional sp3 covalent orbitals at 109.47°. Pulled from molten quartz-derived polysilicon into 300 mm diameter single-crystal boules free of dislocations, monocrystalline silicon is the physical foundation of both digital computing and global solar power.",
            "Because its lattice is completely continuous with zero grain boundaries (unlike polycrystalline ingots), photo-generated electrons and holes survive for milliseconds without getting trapped at crystal defects—traveling all the way across a wafer to deliver clean DC power.",
            "Since Vanguard 1 became the first solar-powered satellite in 1958 (silently orbiting Earth to this day!), crystalline silicon solar wings have powered the International Space Station, Hubble upgrades, and NASA's Europa Clipper."
        ],
        "how_it_conducts": [
            "Precision Impurity Band Conduction (1.12 eV): Substituting 1 boron atom per million silicon atoms creates mobile positive 'holes' (p-type); substituting 1 phosphorus atom per million creates mobile conduction 'electrons' (n-type). Where p-type and n-type regions meet inside the same single crystal, charge diffusion builds a permanent internal electric field (~0.7 V across <1 micrometer) that acts as a one-way check valve for electrons!",
            "Indirect-Bandgap Phonon-Assisted Absorption: Silicon absorbs all photons from UV out to 1,107 nm near-infrared. Because its conduction-band minimum is offset in crystal momentum, absorbing red/IR photons involves a lattice phonon—requiring ~130–180 um wafer thickness while suppressing wasteful radiative re-emission.",
            "High Thermal Conduction (~148 W/m·K) & 1,550 nm Optical Transparency: Phonons carry heat efficiently across silicon chips, and infrared laser light beyond 1,200 nm glides through crystalline silicon waveguides with minimal loss."
        ],
        "energy_and_light": [
            "Direct Sunlight-to-Electricity Conversion (Up to 26.8% Single-Junction): Modern heterojunction back-contact monocrystalline silicon cells convert over one-quarter of full-spectrum solar irradiance directly into silent, zero-fuel DC power for decades.",
            "Chip-Scale Silicon Raman Lasers & Photonic Interconnects: Although indirect-bandgap silicon cannot easily emit p-n diode light on its own, optical engineers bond III-V (`InP`/`GaAs`) gain chiplets onto etched crystalline silicon ring-resonator circuits to transmit terabits of laser data per millimeter.",
            "Overall Function: Humanity's primary terawatt-scale solid-state solar energy converter and microelectronic host crystal."
        ],
    },
    {
        "id": "CRYS-10",
        "name": "Gallium Arsenide & Triple-Junction III-V Solar Crystals",
        "formula": "GaAs & InGaP / GaAs / Ge",
        "system": "Cubic",
        "space_group": "F-43m (Zincblende, Point Group -43m)",
        "category": "Record-Efficiency Mars Rover & Deep-Space Solar Arrays + 808 nm Pump Lasers",
        "accent": "#ec4899",
        "bandgap_eV": 1.42,
        "sigma_S_m": "1e-6 semi-insulating -> 1e5 doped (6x higher e- mobility than Si!)",
        "kappa_W_mK": 55.0,
        "eps_r": 12.9,
        "density": 5.32,
        "mohs": 4.5,
        "mode": "photovoltaic",
        "params": {"sq_limit_pct": 33.7, "practical_eff_pct": 39.2},
        "growth": "MOCVD / Molecular Beam Epitaxy (MBE) atomic-layer single-crystal heteroepitaxy",
        "what_it_is": [
            "Gallium Arsenide (GaAs) is a III-V compound semiconductor crystallizing in the non-centrosymmetric cubic zincblende structure (space group F-43m). Unlike silicon's 1.12 eV indirect gap, GaAs possesses a **1.42 eV direct bandgap** sitting dead-center on the theoretical Shockley-Queisser peak for solar conversion—and nearly identical lattice spacing to Aluminum Arsenide (AlAs), Indium Gallium Phosphide (InGaP), and Germanium (Ge)!",
            "That lattice-matching miracle lets MBE/MOCVD reactors grow **monolithic multi-junction crystal stacks** atom-for-atom on one wafer: a top InGaP sub-cell (1.88 eV) harvests high-energy blue/green photons, a middle GaAs sub-cell (1.42 eV) harvests red photons, and a bottom Ge or InGaAs sub-cell (0.67–1.0 eV) harvests infrared photons!",
            "Nearly every high-performance Mars rover (*Spirit*, *Opportunity*, *Ingenuity* Mars Helicopter), geostationary communications satellite, and James Webb Space Telescope power wing flies III-V GaAs triple-junction crystals."
        ],
        "how_it_conducts": [
            "Ultra-Fast Electron Mobility (~8,500 cm^2/V·s vs. 1,400 in Si): Because the direct conduction-band valley of GaAs has a tiny effective electron mass (0.067 m_e), electrons accelerate 6x faster under electric fields than in silicon—powering low-noise millimeter-wave deep-space radio amplifiers!",
            "Esaki Tunnel-Diode Interconnects: Between stacked InGaP, GaAs, and Ge sub-cells, heavily doped nanometer-thin crystal 'tunnel junctions' let electrons quantum-mechanically tunnel straight from one cell's conduction band into the next cell's valence band in series—summing cell voltages up to ~2.7 V per wafer!",
            "Superior Space Radiation Hardness: Because direct-bandgap GaAs absorbs 99% of sunlight within just 2 micrometers of the surface (vs. 150 um in silicon), solar-flare protons creating deep crystal traps degrade GaAs cells far less than thick silicon wafers."
        ],
        "energy_and_light": [
            "32–39.2% Multi-Junction Space Solar Power (and 47.6% Under Concentrators!): Splitting the solar spectrum across 3 to 6 epitaxially stacked III-V crystal junctions shatters the 33.3% single-junction limit, squeezing maximum watts out of limited Mars helicopter rotor area (`Ingenuity`).",
            "High-Power Infrared Laser Diodes & VCSELs (808–980 nm): Forward-biasing AlGaAs/InGaAs quantum wells converts electrical power into laser light at >70% wall-plug efficiency—serving as the optical pump engine inside `Nd:YAG`/`Yb:YAG` lasers (`CRYS-18`/`19`) and 3D lidar face/docking sensors!",
            "Overall Function: Gold-standard aerospace photovoltaic crystal and ultra-efficient near-infrared laser diode emitter."
        ],
    },
    {
        "id": "CRYS-11",
        "name": "Gallium Nitride & InGaN",
        "formula": "GaN / In_xGa_(1-x)N",
        "system": "Hexagonal",
        "space_group": "P6_3mc (Wurtzite, Point Group 6mm)",
        "category": "Solid-State Blue/White LEDs, Violet Lasers & Radiation-Hard 2DEG Power Switches",
        "accent": "#2563eb",
        "bandgap_eV": 3.4,
        "sigma_S_m": "1.5e4 (n/p Doped & Polarization 2DEG)",
        "kappa_W_mK": 210.0,
        "eps_r": 8.9,
        "density": 6.15,
        "mohs": 8.5,
        "mode": "electroluminescent_semiconductor",
        "params": {"wall_plug_efficiency_pct": 72.0},
        "growth": "MOCVD heteroepitaxy on sapphire/SiC & ammonothermal bulk GaN crystal growth",
        "what_it_is": [
            "Gallium Nitride (GaN) crystallizes in the polar hexagonal wurtzite lattice (P6_3mc), linking small, strongly electronegative nitrogen atoms to gallium in a tough (Mohs 8.5), radiation-resistant covalent-ionic network. Alloying with indium (InGaN) or aluminum (AlGaN) spans bandgaps continuously from 0.7 eV infrared through 3.4 eV UV all the way to 6.2 eV deep UV!",
            "Before single-crystal p-type GaN was solved in the early 1990s (2014 Physics Nobel Prize), humanity had red and green LEDs—but no bright blue LED to create efficient solid-state white light or high-density Blu-ray optical storage.",
            "Simultaneously, GaN's polar crystal symmetry unlocked High-Electron-Mobility Transistors (HEMTs) that switch hundreds of volts in nanoseconds inside spacecraft DC buses and phased-array radars."
        ],
        "how_it_conducts": [
            "Polarization-Induced 2D Electron Gas (2DEG): Because wurtzite AlGaN/GaN heterointerfaces have an abrupt jump in spontaneous and piezoelectric crystal polarization, a dense sheet of mobile electrons (~10^13 e-/cm^2) forms right at the crystal boundary *without impurity scattering*—delivering ultra-low on-resistance and 3.3 MV/cm breakdown strength!",
            "Defect-Insensitive InGaN Quantum-Well Emission: Even when grown on lattice-mismatched sapphire with 10^8 threading dislocations per cm^2, nanoscale indium-rich clusters localize electrons and holes away from defects so they recombine radiatively into brilliant blue photons!",
            "High Phonon Thermal Transport (~210 W/m·K): Stiff Ga-N bonds evacuate heat 4x faster than GaAs—and even faster when bonded directly to CVD diamond (`CRYS-30`)."
        ],
        "energy_and_light": [
            "70%+ Wall-Plug Solid-State Lighting & Visible Laser Diodes: Blue InGaN chips paired with Ce:YAG crystal phosphors deliver >200 lumens per watt—transforming spacecraft habitat grow-lights (`USSA-304`) and crew circadian lighting (`USSA-401`) at a fraction of fluorescent/incandescent mass and power.",
            "98–99% Efficient Power Conversion & Deep-UV Water Sterilization: GaN HEMT converters slash heat waste in solar microgrids, while AlGaN deep-UVC LEDs (265 nm) disinfect recycled habitat drinking water instantly with zero toxic mercury.",
            "Overall Function: Master visible/UV solid-state light emitter and high-frequency space power semiconductor."
        ],
    },
    {
        "id": "CRYS-12",
        "name": "4H-Silicon Carbide (Synthetic Moissanite)",
        "formula": "4H-SiC",
        "system": "Hexagonal",
        "space_group": "P6_3mc (4-Layer Hexagonal Polytype, Point Group 6mm)",
        "category": "Extreme-Temperature (600 °C) Venus/Space Power Electronics & Quantum Color Centers",
        "accent": "#06b6d4",
        "bandgap_eV": 3.26,
        "sigma_S_m": "1e-8 semi-insulating -> 1e4+ N/Al doped",
        "kappa_W_mK": 370.0,
        "eps_r": 9.7,
        "density": 3.21,
        "mohs": 9.25,
        "mode": "betavoltaic_quantum_emitter",
        "params": {"nv_zero_phonon_line_nm": 1078.0, "thermal_to_copper_ratio": 0.93, "lifespan_years": 40.0},
        "growth": "Physical Vapor Transport (PVT / Sublimation) above 2,200 °C in argon/graphite furnaces",
        "what_it_is": [
            "Silicon Carbide (SiC) occurs naturally only as tiny stardust grains in meteorites ('moissanite', discovered by Henri Moissan in Canyon Diablo meteor iron in 1893!). Built from 50% silicon and 50% carbon in corner-sharing sp3 tetrahedra, SiC exhibits **polytypism**: over 250 distinct crystal stacking sequences (`3C` cubic, `4H` hexagonal, `6H` hexagonal) with the exact same chemical formula!",
            "Among them, **4H-SiC** (an ABAC four-layer hexagonal repeat) is the undisputed superstar of high-voltage power engineering and extreme-environment planetary electronics, boasting Mohs 9.25 hardness (harder than sapphire!) and sublimation resistance above 2,700 °C.",
            "NASA Glenn Research Center demonstrated 4H-SiC integrated circuits running continuously for weeks inside a simulated **460 °C, 90-bar sulfuric-acid Venus surface chamber** with *zero* active cooling—conditions where silicon chips die in seconds!"
        ],
        "how_it_conducts": [
            "Ultra-Low Intrinsic Leakage Up to 600+ °C (E_g = 3.26 eV): Silicon's 1.12 eV gap floods with thermal runaway electrons above ~175 °C. In 4H-SiC, the 3.26 eV wide gap keeps thermal leakage negligible past 600 °C, while nitrogen (n-type) and aluminum (p-type) doping provide clean transistor switching up to 1,200–10,000 V!",
            "Copper-Rivaling Phonon Heat Conduction (~370–490 W/m·K): Light Si and C atoms bonded covalently conduct heat nearly as fast as pure metallic copper (400 W/m·K)—preventing hot-spot burnouts in megawatt electric propulsion inverters.",
            "Telecom-Band Quantum Spin Defects: Silicon-vacancy (V_Si) and divacancy (VV0) defects in 4H-SiC act as optically addressable quantum spins emitting near-infrared single photons (900–1,130 nm) right on standard 150/200 mm semiconductor wafers!"
        ],
        "energy_and_light": [
            "Megawatt Space Electric Propulsion & EV Power Drives: 4H-SiC MOSFETs power Hall-effect ion thruster supplies, lunar microgrid transformers, and modern electric vehicles—cutting switching losses by 50–70% compared to silicon IGBTs.",
            "Historical First LED & Modern Betavoltaic / UV Detectors: In 1907, H.J. Round observed the very first solid-state electroluminescence ('yellow glow') on a SiC crystal! Today, radiation-hard 4H-SiC p-i-n diodes serve as solar-blind UV flame/flare sensors and long-life betavoltaic micro-power cells.",
            "Overall Function: Indestructible extreme-temperature power crystal, ultra-light space telescope mirror substrate, and wafer-scale quantum emitter."
        ],
    },
    {
        "id": "CRYS-13",
        "name": "Cadmium Telluride & CdZnTe (CZT)",
        "formula": "CdTe / Cd_(1-x)Zn_xTe",
        "system": "Cubic",
        "space_group": "F-43m (Zincblende, Point Group -43m)",
        "category": "Optimal Single-Junction Thin-Film Solar Power & Room-Temp Direct Gamma Camera",
        "accent": "#8b5cf6",
        "bandgap_eV": 1.45,
        "sigma_S_m": "1e-8 (High-Resistivity CZT) -> 1e1 (Solar Thin Film)",
        "kappa_W_mK": 6.2,
        "eps_r": 10.2,
        "density": 5.85,
        "mohs": 2.8,
        "mode": "photovoltaic",
        "params": {"sq_limit_pct": 33.6, "practical_eff_pct": 22.6},
        "growth": "Close-Spaced Sublimation (CSS) for gigawatt solar glass; Traveling Heater Method (THM) for CZT single crystals",
        "what_it_is": [
            "Cadmium Telluride (CdTe) and its ternary alloy Cadmium Zinc Telluride (CZT, ~10% Zn raising bandgap to ~1.57 eV) crystallize in the cubic zincblende lattice. CdTe's 1.45 eV direct bandgap sits virtually dead-on the 1.4 eV thermodynamic bullseye for converting Earth's AM1.5 and space AM0 solar spectrum with a single junction!",
            "Unlike volatile elements individually, Cd and Te react exothermically into a remarkably stable, high-melting (1,092 °C) ionic-covalent crystal that sublimes congruently—allowing 3-micrometer solar films to be deposited onto meter-wide sheets in minutes.",
            "Meanwhile, high-atomic-number (Z = 48 & 52, density 5.85 g/cm^3) single-crystal **CZT** revolutionized astrophysics and nuclear medicine by detecting X-rays and gamma rays *directly* as electrical pulses at room temperature without needing cryogenic liquid nitrogen!"
        ],
        "how_it_conducts": [
            "Direct-Gap Optical Absorption vs. High-Resistivity Single-Crystal Drift: In solar CdTe, a 2 um film absorbs >95% of sunlight above 1.45 eV (855 nm). In detector-grade single-crystal CZT, alloying Zn widens the bandgap to 1.57 eV and pushes bulk resistivity to ~10^10 ohm·cm so background dark current stays tiny even under 1,000 V bias!",
            "Asymmetric Electron vs. Hole Mobility-Lifetime (mu*tau): In CZT, electrons race swiftly across centimeter-thick crystals to pixelated anodes (mu_e ~ 1,000 cm^2/V·s), while slower holes require clever 'coplanar-grid' or small-pixel electrode geometry so every gamma photon's exact energy is measured to <1% resolution!",
            "Low Thermal Conductivity (~6.2 W/m·K): Heavy Cd and Te masses keep acoustic phonon velocities low."
        ],
        "energy_and_light": [
            "Lowest-Carbon-Footprint Utility Thin-Film Photovoltaics: CdTe thin-film modules generate tens of gigawatts of clean electricity worldwide with energy-payback times under 6 months and strong tolerance to high ambient desert temperatures.",
            "Space Hard-X-Ray Telescopes (NASA *Swift* BAT & *NuSTAR*): Rather than converting gamma rays to light first like a scintillator (`CRYS-09`), CZT crystals convert each incoming 10–600 keV X-ray/gamma photon *directly* into tens of thousands of electron-hole pairs—imaging black holes, neutron-star mergers, and solar flares from orbit!",
            "Overall Function: Direct solar-to-DC thin-film workhorse and premier room-temperature hard-X-ray/gamma-ray semiconductor crystal."
        ],
    },
    {
        "id": "CRYS-14",
        "name": "Metal-Halide Perovskites",
        "formula": "FAPbI3 / CsPbBr3",
        "system": "Tetragonal / Orthorhombic / Cubic",
        "space_group": "Pm-3m / Pnma (ABX3 Halide Perovskite)",
        "category": "Ultralight Flexible Space Solar Blankets (>25 W/g) & Quantum-Pure Green/Red LEDs",
        "accent": "#f472b6",
        "bandgap_eV": 1.55,
        "sigma_S_m": "1e-2 photo-active (Mixed Electronic-Ionic Semiconductor)",
        "kappa_W_mK": 0.5,
        "eps_r": 24.0,
        "density": 4.16,
        "mohs": 2.5,
        "mode": "photovoltaic",
        "params": {"sq_limit_pct": 31.4, "practical_eff_pct": 26.1},
        "growth": "100 °C liquid-ink slot-die/blade crystallization & inverse-temperature single-crystal growth",
        "what_it_is": [
            "Metal-halide perovskites build corner-sharing [PbI6]4- or [PbBr6]4- halide octahedra around cage cations like formamidinium (FA+) or cesium (Cs+). In barely 15 years, their solar conversion efficiency rocketed from 3.8% to >26.1% single-junction and **>34% stacked on silicon**—the fastest efficiency climb in the history of energy materials!",
            "Because these crystals precipitate out of mild solvent inks at ~100 °C, an astronaut crew or automated roll-to-roll printer could literally print kilometer-scale solar blankets onto ultralight polyimide foil in orbit!",
            "All-inorganic Cesium Lead Bromide (CsPbBr3) single crystals and quantum dots simultaneously set records as ultra-bright green light emitters and sensitive X-ray detectors."
        ],
        "how_it_conducts": [
            "Defect-Tolerant Polaronic Transport: Dynamic screening by the polarizable Pb-halide lattice wraps moving electrons and holes in 'large polarons' that glide past crystal vacancies without recombining as waste heat—yielding >1–10 um diffusion lengths in low-temp films!",
            "Mixed Halide-Ion Drift & Stabilization: Because halide vacancies have modest activation barriers (~0.3–0.6 eV), prolonged DC fields can nudge I- or Br- ions unless passivated with 2D bulky-cation barrier layers.",
            "Ultralow 'Phonon-Glass' Heat Conduction (~0.5 W/m·K): Rattling cage cations scatter heat phonons down to polymer-like levels while keeping electronic bands crisp."
        ],
        "energy_and_light": [
            "High-Specific-Power Space Solar Blankets & Radiation Self-Healing: Sub-micron perovskite solar cells weigh almost nothing (>25 W per gram of active layer) and have demonstrated remarkable low-temperature 'self-annealing' recovery from proton displacement damage on ISS and suborbital flights!",
            "Rec.2020 Pure-Color LEDs & Micro-Lasers: CsPbBr3 micro-platelets lase under low optical pump thresholds and emit 95%+ photoluminescence quantum yield green light.",
            "Overall Function: Printable ultralight space photovoltaic contender, silicon-tandem booster, and tunable halide photonic crystal."
        ],
    },
    {
        "id": "CRYS-15",
        "name": "Indium Phosphide & InGaAs",
        "formula": "InP / In_0.53Ga_0.47As",
        "system": "Cubic",
        "space_group": "F-43m (Zincblende, Point Group -43m)",
        "category": "Eye-Safe 1,550 nm Deep-Space Laser Comms, Fiber Backbone & Thermophotovoltaics",
        "accent": "#0ea5e9",
        "bandgap_eV": 1.34,
        "sigma_S_m": "1e4 doped (High-Velocity Ballistic III-V)",
        "kappa_W_mK": 68.0,
        "eps_r": 12.5,
        "density": 4.81,
        "mohs": 4.5,
        "mode": "electroluminescent_semiconductor",
        "params": {"wall_plug_efficiency_pct": 52.0},
        "growth": "Liquid-Encapsulated Czochralski (LEC) / VGF high-pressure phosphorus melt + MOCVD epitaxy",
        "what_it_is": [
            "Indium Phosphide (InP) is a binary III-V zincblende crystal (E_g = 1.34 eV) whose lattice constant (5.8687 Å) matches ternary In_0.53Ga_0.47As (E_g = 0.74 eV) and quaternary InGaAsP alloys to perfection! Every transoceanic internet fiber cable AND NASA's **1,550 nm Deep Space Optical Communications (DSOC)** link relies on InP-based laser diodes and single-photon/avalanche detectors.",
            "Why 1,550 nm? Because 1,550 nm infrared light (~0.80 eV) hits the lowest-loss window in silica glass fibers, penetrates Earth atmospheric haze better than visible light, has half the solar background sky-glow photons per watt of visible wavelengths, and is **eye-safe** at much higher powers because the human cornea/lens absorbs 1,550 nm before it can focus onto the retina!",
            "InP also exhibits exceptional radiation tolerance in Van Allen belt orbits due to low defect-recombination cross sections."
        ],
        "how_it_conducts": [
            "High Peak Drift Velocity (>2.5 x 10^7 cm/s): Electrons in InP reach higher peak drift velocities under strong electric fields than in either silicon or GaAs, enabling >500 GHz to 1 THz Indium-Phosphide heterojunction bipolar transistors (HBTs) and sub-millimeter planetary atmosphere radiometers!",
            "Lattice-Matched Quantum Wells (1,200–1,650 nm): Strained InGaAsP quantum wells grown on InP confine electrons and holes for low-threshold distributed-feedback (DFB) single-frequency lasing with kilohertz narrow linewidths—ideal for `USSA-104` coherent phase-locked inter-satellite links!",
            "Thermal Conduction (~68 W/m·K): Superior to GaAs (55 W/m·K), aiding continuous-wave laser diode heat dissipation."
        ],
        "energy_and_light": [
            "Coherent 1,550 nm Interplanetary Laser Transmitters & Lidar: Powers SpaceX/SDA orbital optical mesh crosslinks, NASA DSOC ground-uplink/beacon architectures, and autonomous spacecraft rendezvous Doppler lidars.",
            "Thermophotovoltaic (TPV) Heat-to-Electricity Conversion (>40% Certified!): Pairing a narrow-gap InGaAs-on-InP cell (0.74 eV) with a glowing 1,900–2,200 °C thermal radiator + gold back-surface mirror reflects sub-bandgap infrared photons back to the heater to keep it hot while converting above-bandgap thermal glow into electricity at **>40% measured efficiency**—a compact solid-state rival to steam turbines and radioisotope generators!",
            "Overall Function: Master crystal of eye-safe 1,550 nm laser communications, THz sensing, and high-efficiency thermophotovoltaic heat conversion."
        ],
    },
    {
        "id": "CRYS-16",
        "name": "Ruby & Titanium-Doped Sapphire (Corundum)",
        "formula": "Al2O3 : Cr3+ / Ti3+",
        "system": "Trigonal",
        "space_group": "R-3c (Point Group -3m)",
        "category": "First Coherent Red Laser (694.3 nm), Terawatt Ultrafast Lasers & Optical Clocks",
        "accent": "#e11d48",
        "bandgap_eV": 8.8,
        "sigma_S_m": "1e-14 (Ultra-Hard Dielectric Host)",
        "kappa_W_mK": 35.0,
        "eps_r": 9.4,
        "density": 3.98,
        "mohs": 9.0,
        "mode": "laser_gain",
        "params": {"pump_nm": 532.0, "emit_nm": 795.0},
        "growth": "Verneuil flame-fusion, Czochralski & Heat-Exchanger Method (HEM) at 2,050 °C",
        "what_it_is": [
            "Corundum (crystalline Al2O3, Mohs 9.0) packs oxygen ions into hexagonal close-packed layers with Al3+ filling two-thirds of the octahedral interstices. Pure Al2O3 is water-clear sapphire; trace Cr3+ (~0.05%) turns it into crimson **Ruby** (humanity's very first laser in May 1960!), while trace Ti3+ (~0.1%) creates **Titanium-Sapphire (Ti:Al2O3)**—the crown jewel of ultrafast laser physics (2018 Nobel Prize for Chirped Pulse Amplification!).",
            "What makes Ti:Sapphire irreplaceable? Its vibronic gain bandwidth spans nearly 450 nanometers (650–1,100 nm)—over 100 terahertz of optical bandwidth! Via Fourier's uncertainty relation (Delta_nu * Delta_t >= 0.44), locking 100 THz of crystal modes in phase (`Delta_phi = 0`, `USSA-104`!) compresses light into **5-femtosecond** flashes!",
            "Undoped single-crystal sapphire simultaneously serves as virtually unscratchable spacecraft optical windows and cryogenic microwave maser resonators."
        ],
        "how_it_conducts": [
            "Gigawatt-Proof Electrical Insulation (E_g = 8.8 eV): Sapphire's huge 8.8 eV bandgap and ~10^-14 S/m conductivity withstand intense petawatt-per-cm^2 laser electric fields without premature dielectric breakdown.",
            "Cryogenic Phonon Super-Highway: Room-temperature thermal conductivity (~35 W/m·K) already beats stainless steel, and cooling a Ti:Sapphire crystal to 77 K (liquid nitrogen) suppresses phonon Umklapp scattering so thermal conductivity rockets past **1,000 W/m·K**—eliminating thermal beam distortion!",
            "Octahedral 3d Crystal-Field Splitting: Electrostatic repulsion from the six surrounding O2- neighbors splits Ti3+'s lone 3d1 electron into 2T2g and 2Eg manifolds coupled strongly to Al-O vibrations."
        ],
        "energy_and_light": [
            "Ultrafast Terawatt/Petawatt Laser Pulses & Optical Frequency Combs: Pumped at 532 nm, Ti:Sapphire emits coherent ~795 nm pulses (66.9% quantum-defect limit). Frequency combs generated in Ti:Sapphire link optical atomic clocks (`DCAP-16`) to GPS/deep-space navigation with 18-digit precision!",
            "Cryogenic Sapphire Whispering-Gallery Oscillators: Ultra-pure undoped sapphire cylinders cooled to 4–7 K sustain electromagnetic 'whispering-gallery modes' with Q > 10^9—producing the lowest phase-noise microwave reference signals ever measured!",
            "Overall Function: Broadest-bandwidth solid-state ultrafast laser crystal and ultra-low-loss optical/microwave resonator."
        ],
    },
]
