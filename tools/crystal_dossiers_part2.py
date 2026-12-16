# Copyright 2024-2026 Nicole Bess
# SPDX-License-Identifier: AGPL-3.0-only OR LicenseRef-NicoleBess-Commercial
#
# Dual-licensed under the GNU Affero General Public License v3.0 (AGPL-3.0)
# OR a separately executed formal Commercial License Contract with Nicole Bess.
# See LICENSE and COMMERCIAL_LICENSE_CONTRACT_TEMPLATE.md for full terms.

"""
Part 2 of the 32-Crystal Solid-State Physics & Mineralogy Compendium (CRYS-17 .. CRYS-32).
Covers Laser Garnets, Nonlinear Borates/Phosphates, Seebeck Thermoelectrics, Natural Sulfide Semiconductors,
Superionic Solid-State Battery Crystals, High-Tc Superconductors, Scintillators, Persistent Traps,
Magnetic Spin-Wave Crystals, Triclinic Kyanite, Tetragonal Rutile, and Quantum Diamond.
"""

from __future__ import annotations
from typing import Any, Dict, List

CRYSTALS_PART2: List[Dict[str, Any]] = [
    {
        "id": "CRYS-17",
        "name": "Alexandrite & Emerald (Chrysoberyl / Beryl : Cr3+)",
        "formula": "BeAl2O4:Cr3+ (Alexandrite) / Be3Al2Si6O18:Cr3+ (Emerald)",
        "system": "Orthorhombic (Alexandrite) & Hexagonal (Emerald)",
        "space_group": "Pnma (Alexandrite) / P6/mcc (Emerald)",
        "category": "Thermally Boosted Tunable Vibronic Laser (700–820 nm) & Atmospheric Space Lidar",
        "accent": "#10b981",
        "bandgap_eV": 7.8,
        "sigma_S_m": "1e-14 (Hard Beryllium-Aluminate Insulator)",
        "kappa_W_mK": 23.0,
        "eps_r": 9.8,
        "density": 3.70,
        "mohs": 8.5,
        "mode": "laser_gain",
        "params": {"pump_nm": 638.0, "emit_nm": 755.0},
        "growth": "Czochralski pulling from iridium crucibles (Alexandrite); hydrothermal/flux synthesis (Emerald)",
        "what_it_is": [
            "Alexandrite is chromium-doped chrysoberyl (BeAl2O4:Cr3+, orthorhombic space group Pnma, Mohs 8.5), famous as a natural gemstone that looks **emerald green in daylight** and **raspberry red under incandescent candlelight** because its Cr3+ absorption band sits right on the yellow eye-sensitivity peak! Its hexagonal ring-silicate cousin, synthetic **Emerald** (`Be3Al2Si6O18:Cr3+`), served in NASA's ultra-low-noise cryogenic microwave maser amplifiers for the Deep Space Network!",
            "In laser physics, synthetic Alexandrite does something almost counter-intuitive: unlike nearly every other laser crystal—which loses power when warmed—Alexandrite's laser gain **actually increases as you heat the crystal from 25 °C up to 75–100 °C**!",
            "Why? Because gentle heat thermally populates the vibronic upper laser level (`4T2`) from a long-lived storage reservoir (`2E`, ~260 us lifetime)—combining huge Q-switched pulse storage with smooth wavelength tunability from 701 to 818 nm!"
        ],
        "how_it_conducts": [
            "Wide-Gap Insulator (E_g = 7.8 eV) With High Thermal Shock Strength: Alexandrite conducts zero DC electricity (~10^-14 S/m) while conducting heat twice as fast as Nd:YAG (~23 W/m·K vs. 14 W/m·K), giving it 5x higher thermal-shock fracture resistance under intense red-diode pumping!",
            "Dual Octahedral Mirror vs. Inversion Sites: Only Cr3+ ions sitting on the non-centrosymmetric mirror-symmetry `Al(II)` sites participate strongly in stimulated laser emission, producing naturally linearly polarized laser beams without extra intracavity polarizers.",
            "Microwave Maser Spin Resonance (Ruby & Emerald): At 4 K in a magnetic field, Cr3+ ground-state spin sublevels amplify faint X-band/Ka-band spacecraft telemetry with near-quantum-limited noise temperatures (<2–4 K)!"
        ],
        "energy_and_light": [
            "84.5% Quantum-Ceiling Red-Diode-Pumped Space Lidar: Pumped directly by high-efficiency 638–680 nm AlGaInP red laser diodes and emitting at 755–770 nm, Alexandrite tunes directly onto atmospheric potassium, iron, oxygen A-band (760 nm), and water-vapor absorption lines—making it a premier candidate for orbital Earth-climate and Mars upper-atmosphere wind/temperature Doppler lidars!",
            "Dermatology & Precision Photo-Acoustic Pulses: Generates clean 50-nanosecond to picosecond pulses worldwide.",
            "Overall Function: Unique heat-enhanced tunable solid-state laser crystal and ultra-low-noise deep-space maser host."
        ],
    },
    {
        "id": "CRYS-18",
        "name": "Neodymium-Doped YAG (Nd:YAG)",
        "formula": "Nd3+ : Y3Al5O12",
        "system": "Cubic",
        "space_group": "Ia-3d (Body-Centered Cubic Garnet)",
        "category": "High-Power 1,064 nm Planetary Laser Altimeters (LOLA/MOLA) & Solar-Pumped Lasers",
        "accent": "#a78bfa",
        "bandgap_eV": 6.5,
        "sigma_S_m": "1e-13 (Isotropic Cubic Oxide Garnet)",
        "kappa_W_mK": 14.0,
        "eps_r": 11.7,
        "density": 4.56,
        "mohs": 8.5,
        "mode": "laser_gain",
        "params": {"pump_nm": 808.0, "emit_nm": 1064.0},
        "growth": "Czochralski single-crystal boules (1,970 °C) & vacuum-sintered transparent laser ceramics",
        "what_it_is": [
            "Neodymium-doped Yttrium Aluminum Garnet (Nd:YAG) substitutes ~1% Nd3+ ions into the 8-coordinated dodecahedral Y3+ cages of cubic Y3Al5O12 (space group Ia-3d). Because the garnet crystal is strictly cubic, light travels isotropically in all directions without natural birefringence—allowing meter-scale ceramic slabs and space-qualified monolithic ring oscillators ('NPRO's).",
            "Since 1964, Nd:YAG has been the rugged workhorse of planetary science: NASA's Mars Orbiter Laser Altimeter (`MOLA`), Mercury Laser Altimeter (`MLA`), and Lunar Orbiter Laser Altimeter (`LOLA`) fired billions of Q-switched Nd:YAG 1,064 nm laser shots from orbit to map three worlds in 3D!",
            "Meanwhile, Cerium-doped YAG (`Ce:YAG`) serves as the non-degrading yellow-green crystal phosphor inside automotive laser headlights and white GaN LEDs."
        ],
        "how_it_conducts": [
            "Insulating Garnet Host (6.5 eV) & Shielded 4f Electrons: While the oxide host blocks electricity (~10^-13 S/m) and conducts heat steadily (~14 W/m·K), Nd3+'s optically active 4f3 electrons sit shielded beneath closed 5s2 5p6 shells—yielding sharp, low-threshold lasing even at room temperature.",
            "Ideal Four-Level Laser Energy Ladder: 808 nm diode photons pump Nd3+ to `4F5/2`, which relaxes non-radiatively to the `4F3/2` upper level (230 us storage lifetime), lases down to `4I11/2` (emitting 1,064 nm), and instantly drains to the ground state via multi-phonon emission—so population inversion starts at very low pump power!",
            "Monolithic Non-Planar Ring Oscillator (NPRO): Carving a tiny single crystal of Nd:YAG into a total-internal-reflection polygon in a magnetic field creates an ultra-stable 1-kHz-linewidth laser used in LIGO gravitational-wave interferometers and `GRACE-FO` satellite gravity-mapping links!"
        ],
        "energy_and_light": [
            "75.9% Quantum-Ceiling Laser Source & LIGO Gravitational Interferometry: Diode-pumped Nd:YAG achieves >50% optical-to-optical efficiency, powering satellite laser ranging, space-debris tracking, and LIGO's ultra-quiet interferometers.",
            "Direct Solar-Pumped Orbital Power Beaming (Cr,Nd:YAG): Co-doping YAG with Cr3+ (which absorbs broad visible sunlight and transfers energy via Förster resonance to Nd3+) allows parabolic orbital mirrors to pump the crystal directly with raw sunlight—converting unfocused solar rays into a tight 1,064 nm beam aimed at lunar night rovers!",
            "Overall Function: Flight-proven planetary lidar, ultra-stable space interferometer laser, and solar-pumped beam converter."
        ],
    },
    {
        "id": "CRYS-19",
        "name": "Ytterbium-Doped YAG & Yb:CaF2",
        "formula": "Yb3+ : Y3Al5O12",
        "system": "Cubic",
        "space_group": "Ia-3d (Cubic Garnet)",
        "category": "Ultra-Low-Heat (>91% Quantum Limit!) Multi-Kilowatt Thin-Disk & Picosecond Lasers",
        "accent": "#c084fc",
        "bandgap_eV": 6.5,
        "sigma_S_m": "1e-13 (Dielectric Garnet)",
        "kappa_W_mK": 11.0,
        "eps_r": 11.7,
        "density": 4.65,
        "mohs": 8.5,
        "mode": "laser_gain",
        "params": {"pump_nm": 940.0, "emit_nm": 1030.0},
        "growth": "Czochralski growth up to 10–25% Yb doping (matching Y3+ ionic radius with minimal strain)",
        "what_it_is": [
            "What limits how powerful a crystal laser can get before heat cracks the crystal? The **quantum defect**—the energy difference between each absorbed pump photon and each emitted laser photon! Ytterbium-doped YAG (Yb3+:YAG) solves that problem better than almost any ion in the periodic table.",
            "Because Yb3+ has `4f13` electronic configuration—just one electron short of a full 4f14 shell!—its energy level diagram consists of **only two electronic manifolds** (`2F7/2` ground state and `2F5/2` excited state). There are *zero* higher 4f states to steal energy via excited-state absorption, cross-relaxation, or upconversion!",
            "Pumped at 940 nm (or 969 nm 'zero-phonon line'!) and lasing at 1,030 nm, less than **6% to 9%** of absorbed optical energy turns into heat—over 3x less waste heat per watt than Nd:YAG!"
        ],
        "how_it_conducts": [
            "Thin-Disk Axial Phonon Heat Extraction: Slicing Yb:YAG into a 150-micrometer wafer soldered directly onto a CVD diamond (`CRYS-30`) heat spreader turns heat flow strictly one-dimensional along the laser axis—eliminating radial thermal lensing even at tens of kilowatts of continuous optical power!",
            "Millisecond Energy Storage (~951 us): Yb3+'s excited lifetime is ~4x longer than Nd:YAG, storing massive optical energy from inexpensive continuous-wave InGaAs laser diodes.",
            "Cryogenic Quasi-Three-Level Boost: At 300 K, the lower laser level sits inside the thermal tail of the ground manifold; cooling Yb:YAG to 77–150 K empties that lower rung completely while tripling thermal conductivity!"
        ],
        "energy_and_light": [
            "91.3% Quantum-Defect Limit Multi-Kilowatt Coherent Light Engine: Industrial and aerospace thin-disk Yb:YAG lasers achieve **>70–80% optical-to-optical efficiency** and >50% total electrical wall-plug efficiency—making coherent 1,030 nm laser light almost as efficient to generate as an LED lightbulb!",
            "Orbital Debris Laser Nudging & High-Throughput In-Space Additive Manufacturing: Multi-kilowatt Yb:YAG beams sinter refractory titanium/regolith powders in vacuum (`USSA-304`) and can impart gentle photon/ablation momentum to steer small orbital debris away from collisions.",
            "Overall Function: Lowest-heat, highest-power-scalable solid-state laser gain crystal in modern photonics."
        ],
    },
    {
        "id": "CRYS-20",
        "name": "Lithium Niobate (Bulk & Thin-Film TFLN)",
        "formula": "LiNbO3",
        "system": "Trigonal",
        "space_group": "R3c (Polar Ferroelectric, Point Group 3m)",
        "category": ">100 GHz Electro-Optic Laser Modulators, PPLN Frequency Doublers & Pyroelectric Harvesters",
        "accent": "#2dd4bf",
        "bandgap_eV": 3.78,
        "sigma_S_m": "1e-13 (Ferroelectric Oxide Insulator)",
        "kappa_W_mK": 4.6,
        "eps_r": 28.7,
        "density": 4.65,
        "mohs": 5.5,
        "mode": "pyroelectric_nonlinear_optic",
        "params": {"pyro_uC_m2K": 83.0},
        "growth": "Czochralski melt pulling + electric poling (<1,145 °C) + helium ion-slicing onto SiO2/Si wafers",
        "what_it_is": [
            "Lithium Niobate (LiNbO3) is an artificial ferroelectric crystal whose oxygen octahedra hold off-center Nb5+ and Li+ ions along a polar c-axis, creating a large spontaneous polarization (~71 uC/cm^2). For fifty years it anchored fiber-optic internet modulators and cell-phone Surface Acoustic Wave (SAW) RF filters; today, nanometer-thin **TFLN** wafers sit at the center of integrated photonic AI chips and quantum optical circuits.",
            "By poling alternating +/- ferroelectric stripes every ~6–30 micrometers ('Periodically Poled Lithium Niobate', `PPLN`), engineers enforce quasi-phase-matching (`Delta_phi = 0` in `USSA-104`!) so nonlinear color conversion builds constructively across centimeter-long waveguides!",
            "Magnesium-oxide doping (5% MgO:LiNbO3) suppresses photorefractive optical damage so watts of visible green light pass cleanly."
        ],
        "how_it_conducts": [
            "Femtosecond Pockels Electro-Optic Response (r_33 ~ 31 pm/V): Unlike silicon modulators that rely on injecting and draining sluggish free charge carriers, LiNbO3 shifts its optical refractive index via pure bound-electron/ionic Pockels distortion—operating past **100–200 GHz** with near-zero static capacitor power dissipation!",
            "Piezoelectric Surface Acoustic Waves (SAW): Interdigital metal fingers on LiNbO3 launch 1–3 GHz Rayleigh surface acoustic waves across the crystal top surface with ultra-low insertion loss.",
            "Strong Pyroelectric Charge Generation (p = 83 uC/m^2·K): Rapid temperature changes shift spontaneous polarization strongly along the z-axis."
        ],
        "energy_and_light": [
            "All-Optical Wavelength Shifting (UV-to-Mid-IR) & Entangled Photon Sources: PPLN converts 1,064/1,550 nm lasers into visible 532/775 nm, mid-IR 3,300 nm methane-sensing lidar beams (for Mars trace-gas hunting!), or heralded quantum-entangled photon pairs.",
            "Lunar Day/Night Terminator Pyroelectric Harvesting & Miniature X-Ray Calibrators: Cycling temperature across z-cut LiNbO3 harvests thermal transients into microampere high-voltage charge, and in millimeter vacuum capsules drives batteryless pyroelectric X-ray fluorescence (`XRF`) rock analyzers (`Amptek Cool-X` style) for planetary geology!",
            "Overall Function: Master electro-optic modulator, nonlinear wavelength converter, and pyroelectric high-voltage crystal."
        ],
    },
    {
        "id": "CRYS-21",
        "name": "KTP & Beta-Barium Borate (Nonlinear Optical Crystals)",
        "formula": "KTiOPO4 (KTP) & beta-BaB2O4 (BBO)",
        "system": "Orthorhombic (KTP) & Trigonal (BBO)",
        "space_group": "Pna2_1 (KTP, mm2) / R3c (beta-BBO, 3m)",
        "category": "Green 532 nm Laser Doubling, Deep-UV 205–266 nm Generation & Bell-Test Entanglement",
        "accent": "#22d3ee",
        "bandgap_eV": 6.4,
        "sigma_S_m": "1e-12 (Flux-KTP K+ hopping) / 1e-15 (BBO UV Insulator)",
        "kappa_W_mK": 3.3,
        "eps_r": 12.0,
        "density": 3.85,
        "mohs": 4.5,
        "mode": "pyroelectric_nonlinear_optic",
        "params": {"pyro_uC_m2K": 12.0},
        "growth": "High-temperature molten-salt flux growth (900–1,050 °C) & hydrothermal KTP growth",
        "what_it_is": [
            "Every time you click a green 532 nm astronomy laser pointer, there is actually **no green laser diode** inside! Instead, an infrared 808 nm GaAs diode pumps a tiny Nd:YVO4/Nd:YAG crystal (`1,064 nm`), which shoots straight through a millimeter cube of **Potassium Titanyl Phosphate (KTP)**—halving the wavelength to 532 nm green light right in your hand!",
            "Alongside KTP sits **Beta-Barium Borate (beta-BBO)**: planar [B3O6]3- boroxol rings stacked between Ba2+ layers in non-centrosymmetric trigonal group R3c. Because BBO's boron-oxygen rings have a huge 6.4 eV bandgap (transparent down to **189 nm** deep UV!) and high optical damage threshold (>10 GW/cm^2), BBO reaches deep-UV laser wavelengths where KTP and LiNbO3 turn opaque!",
            "BBO also became famous in Nobel-winning Bell-inequality experiments as the crystal that splits one 405 nm blue GaN laser photon into two polarization-entangled 810 nm photons!"
        ],
        "how_it_conducts": [
            "1D Potassium-Ion Channel Conduction in KTP vs. Pure Insulation in BBO: Interestingly, KTP contains 1D structural zig-zag channels along its c-axis through which K+ ions can hop under strong DC fields (~10^-8 to 10^-12 S/m depending on hydrothermal vs. flux purity), whereas BBO is a strict electrical insulator (~10^-15 S/m).",
            "Birefringent Phase Matching: Using natural birefringence (Delta_n ~ 0.12 in BBO), tilting the crystal to a precise 'phase-matching angle' makes the 1,064 nm ordinary wave travel at the *exact same phase velocity* as the 532 nm or 266 nm extraordinary wave (`USSA-104` phase-lock!).",
            "Modest Phonon Heat Flow (~1.6–3.3 W/m·K): Minimal linear optical absorption keeps self-heating low."
        ],
        "energy_and_light": [
            "Deep-UV 266 nm / 213 nm Astrobiology Raman Lasers: Frequency-quadrupling/quintupling Nd:YAG in BBO generates deep-UV laser pulses (like NASA's *Perseverance* `SHERLOC` deep-UV Raman spectrometer concept) that detect trace organic rings on Martian rocks without background mineral fluorescence!",
            "Space-Borne Quantum Key Distribution (`Micius` Satellite Heritage): Space-qualified KTP (`PPKTP`) and BBO crystals generate millions of entangled photon pairs per second from milliwatts of blue diode power, enabling physics-secured satellite-to-ground encryption keys.",
            "Overall Function: Premier frequency-multiplying UV/visible light converters and entangled-photon crystal sources."
        ],
    },
    {
        "id": "CRYS-22",
        "name": "Bismuth Telluride & Lead Telluride (Thermoelectrics)",
        "formula": "Bi2Te3 / PbTe",
        "system": "Trigonal (Bi2Te3) & Cubic (PbTe)",
        "space_group": "R-3m (Quintuple-Layer Van der Waals) / Fm-3m (Rocksalt)",
        "category": "Solid-State Heat-to-Electricity Seebeck Generators (Voyager & Mars Rover RTGs!)",
        "accent": "#fbbf24",
        "bandgap_eV": 0.15,
        "sigma_S_m": "1.0e5 (Degenerate Narrow-Gap Semiconductor)",
        "kappa_W_mK": 1.5,
        "eps_r": 85.0,
        "density": 7.70,
        "mohs": 2.0,
        "mode": "thermoelectric",
        "params": {"seebeck_uV_K": 220.0, "ZT": 1.2, "delta_T_K": 400.0},
        "growth": "Bridgman directional solidification, zone melting & spark-plasma nanostructured sintering",
        "what_it_is": [
            "How have **Voyager 1 & 2** (now in interstellar space >24 billion km away!) and NASA's **Curiosity** and **Perseverance** Mars rovers generated continuous 100+ watt electrical power for decades with **zero sunlight and zero moving engine parts**? Through **thermoelectric crystals**—specifically Lead Telluride (`PbTe`, used in Mars `MMRTG`s!), Silicon-Germanium (`SiGe`, used in Voyager!), and Bismuth Telluride (`Bi2Te3`, champion near room temperature)!",
            "Bi2Te3 stacks five-atom-thick sheets (`Te-Bi-Te-Bi-Te`) held together by weak van der Waals bonds in rhombohedral space group R-3m—and happens also to be a textbook **3D Topological Insulator** with Dirac-cone metallic surface states!",
            "PbTe crystallizes in the simple cubic rocksalt lattice (Fm-3m) with strongly anharmonic heavy Pb and Te vibrations."
        ],
        "how_it_conducts": [
            "The 'Phonon-Glass, Electron-Crystal' Sweet Spot: A great thermoelectric crystal must solve a paradox (`ZT = S^2 * sigma * T / kappa`): it must conduct **electricity like a good semiconductor** (`sigma ~ 10^5 S/m`) so current flows easily, while **blocking heat like glass** (`kappa ~ 1.5 W/m·K`) so the hot side stays hot and the cold side stays cold! Heavy Bi, Pb, and Te atoms + lone-pair bond anharmonicity scatter heat phonons violently while preserving multi-valley electronic bands (E_g ~ 0.15–0.32 eV).",
            "Seebeck Diffusion EMF (`S ~ 200–250 uV/K`): Heating one end of an n-type/p-type crystal couple drives hot electrons and holes relentlessly toward the cold sink, sustaining a continuous DC voltage `V = N_couples * S * Delta_T` as long as a heat gradient exists!",
            "Peltier Solid-State Cooling (Run in Reverse): Pushing DC current *into* a Bi2Te3 module pumps heat away from infrared space-camera sensors with zero vibration or refrigerant fluids!"
        ],
        "energy_and_light": [
            "Decades-Long Deep-Space Nuclear & Solar-Thermal Electricity: Across a 400 K temperature drop (e.g., Pu-238 heat source or lunar thermal regolith vault vs. cold space radiator), hundreds of PbTe/Bi2Te3 crystal couples deliver 5–8%+ maintenance-free solid-state DC power for 15–45+ years—surviving Martian global dust storms and outer-solar-system darkness where solar panels drop below 0.1%!",
            "Body-Heat & Avionics Waste-Heat Scavenging: Thin Bi2Te3 crystal arrays harvest 5–20 K temperature differences between warm electronics/suits and cold cabin walls into milliwatts for autonomous telemetry.",
            "Overall Function: Proven solid-state heat-engine crystal converting temperature gradients directly into continuous spacecraft power."
        ],
    },
    {
        "id": "CRYS-23",
        "name": "Pyrite ('Fool's Gold') & Galena",
        "formula": "FeS2 (Pyrite) & PbS (Galena)",
        "system": "Cubic",
        "space_group": "Pa-3 (Pyrite) / Fm-3m (Galena)",
        "category": "Earth-Abundant Mineral Semiconductors, Batteryless Crystal-Radio Harvesting & Space Primary Cells",
        "accent": "#eab308",
        "bandgap_eV": 0.95,
        "sigma_S_m": "1e2 (Natural Mineral Semiconductor!)",
        "kappa_W_mK": 19.2,
        "eps_r": 10.9,
        "density": 5.01,
        "mohs": 6.5,
        "mode": "photovoltaic",
        "params": {"sq_limit_pct": 31.0, "practical_eff_pct": 8.4},
        "growth": "Natural hydrothermal brassy cubes; chemical vapor transport & sulfurization thin films",
        "what_it_is": [
            "Long before purified silicon existed, humanity's very first solid-state semiconductor electronics were **natural sulfide crystals** dug straight out of the ground! **Galena** (lead sulfide, PbS, silver-gray cubic crystals, E_g = 0.41 eV) and **Pyrite** (iron disulfide, FeS2, gleaming brass-gold cubes with striated faces in cubic space group Pa-3, E_g = 0.95 eV) are natural mineral semiconductors.",
            "In 1901–1906, Jagadish Chandra Bose and Greenleaf Whittier Pickard pressed a fine metal wire ('cat's whisker') onto Galena and Pyrite crystals—inventing the **point-contact Schottky diode** and launching the **Crystal Radio** era!",
            "Structurally, Pyrite pairs low-spin Fe2+ ions with covalently bonded persulfide dumbbells `[S2]2-`—making it non-magnetic, spark-striking hard (Mohs 6.5; 'pyrite' comes from Greek *pyr* = fire!), and built from two of the cheapest, most abundant elements in the solar system."
        ],
        "how_it_conducts": [
            "Natural Semiconductor Band Transport: Unlike insulating silicate rocks, Pyrite (E_g = 0.95 eV) and Galena (E_g = 0.41 eV bulk, tunable to 1.3 eV in PbS quantum dots!) contain native sulfur/metal off-stoichiometry defects that give natural crystals metallic-looking luster and real room-temperature electrical conductivity (~10 to 1,000 S/m)!",
            "Schottky Point-Contact Rectification: Touching a sharp tungsten or phosphor-bronze wire to Galena/Pyrite creates an asymmetric metal-semiconductor energy barrier that lets AC radio currents pass in **only one direction**—converting ambient AM radio waves directly into audible earphone current!",
            "Enormous Optical Absorption (>5 x 10^5 cm^-1): Pyrite absorbs sunlight 100x more strongly than crystalline silicon—just 40 nanometers of FeS2 absorbs >90% of visible light!"
        ],
        "energy_and_light": [
            "Batteryless RF Energy Harvesting (Crystal Radio Physics) & High-Energy Li/FeS2 Space Batteries: A classic Galena crystal radio requires **zero battery**—every microwatt driving the headphone comes straight out of the harvested radio wave! Meanwhile, ultra-pure FeS2 serves as the high-capacity 4-electron conversion cathode inside **Lithium-Iron-Disulfide (`Li/FeS2`)** cells—prized on spacecraft EVA cameras and emergency beacons for 20-year shelf life, ultralight weight, and -40 °C cold operation!",
            "PbS Infrared Night-Vision Sensors & Quantum-Dot Solar Cells: Cooled PbS crystals served as humanity's first short-wave infrared (1–3 um) star/heat seekers, and size-tuned PbS colloidal nanocrystals harvest infrared sunlight beyond silicon's 1,100 nm cutoff.",
            "Overall Function: Historic birthplace of semiconductor rectification, RF energy harvester, and high-density `Li/FeS2` cathode crystal."
        ],
    },
    {
        "id": "CRYS-24",
        "name": "Garnet Solid Electrolyte (LLZO)",
        "formula": "Li7La3Zr2O12 (Cubic Al/Ta-Stabilized)",
        "system": "Cubic",
        "space_group": "Ia-3d (Body-Centered Cubic Superionic Garnet)",
        "category": "Superionic Solid-State Battery Crystal (Liquid-Fast Li+ Tunnels, Zero Fire Risk!)",
        "accent": "#38bdf8",
        "bandgap_eV": 5.8,
        "sigma_S_m": "0.10 Li+ Ionic (~10^-3 S/cm) | 1e-12 Electronic!",
        "kappa_W_mK": 1.5,
        "eps_r": 45.0,
        "density": 5.10,
        "mohs": 6.5,
        "mode": "superionic_battery",
        "params": {"li_ionic_mS_cm": 1.0, "electronic_S_cm": 1e-14, "voltage_window_V": 5.5},
        "growth": "Solid-state ceramic sintering at 1,150 °C, tape-casting thin membranes & Czochralski single crystals",
        "what_it_is": [
            "Normally we think of liquids conducting ions and solids conducting electrons. **Lithium Lanthanum Zirconate (`Li7La3Zr2O12`, LLZO)** flips that intuition completely upside-down: it is a rock-hard, non-flammable ceramic garnet crystal through which **lithium ions (Li+) race almost as fast as in liquid battery acid**, while **electrons are completely blocked**!",
            "In its Ta- or Al-stabilized cubic garnet structure (space group Ia-3d), LaO8 dodecahedra and ZrO6 octahedra form a rigid 3D stone scaffold penetrated by an interconnected 3D labyrinth of partially occupied tetrahedral and octahedral Li+ cages.",
            "For enclosed spacecraft cabins and EVA suits (`USSA-401`), replacing flammable liquid organic battery electrolytes with non-combustible solid LLZO crystal separators eliminates catastrophic lithium-ion fire/venting risk while unlocking pure lithium-metal anodes (+50% energy density)!"
        ],
        "how_it_conducts": [
            "Pure Single-Ion Superionic Hopping (Transference Number t_Li+ = 0.9999+): Because only ~55–65% of the Li+ sites in cubic LLZO are occupied at any instant, concerted multi-ion hopping lets Li+ glide through 3D bottlenecks with a low activation barrier (~0.30 eV), reaching ~1 mS/cm (`0.1 S/m`) at room temperature!",
            "Simultaneous 5.8 eV Electronic Insulation (~10^-12 S/m): That 11-order-of-magnitude ratio between *high ionic* and *zero electronic* conduction is the exact physics required of an ideal battery electrolyte: ions cross between electrodes internally, forcing electrons to travel around the outside wire to power your spacecraft!",
            "Mechanical Shear Modulus Against Dendrites (~60 GPa): Single-crystal LLZO (zero grain boundaries!) blocks needle-like lithium dendrites that short-circuit conventional separators."
        ],
        "energy_and_light": [
            "500 Wh/kg Solid-State Space & Aviation Batteries: Pairing a thin LLZO crystal membrane with a metallic lithium anode and high-voltage cathode operates safely from -40 °C to >150 °C under hard vacuum without outgassing or thermal runaway.",
            "Neuromorphic Solid-State Ion-Synapse Resistors: Sub-volt reversible Li+ intercalation across nanoscale LLZO films modulates resistance cleanly for ultra-low-power analog AI weights.",
            "Overall Function: Premier non-flammable superionic crystal enabling solid-state lithium-metal energy storage."
        ],
    },
    {
        "id": "CRYS-25",
        "name": "Lithium Iron Phosphate (Olivine Triphylite)",
        "formula": "LiFePO4",
        "system": "Orthorhombic",
        "space_group": "Pnma (Olivine Structure, Point Group mmm)",
        "category": "Ultra-Safe 5,000-Cycle 1D-Tunnel Cathode Crystal for Habitat Solar Microgrids",
        "accent": "#22c55e",
        "bandgap_eV": 3.7,
        "sigma_S_m": "1e-7 bulk (boosted to >1e1 via nanocarbon surface coating) + fast 1D [010] Li+ channels",
        "kappa_W_mK": 3.8,
        "eps_r": 14.0,
        "density": 3.60,
        "mohs": 4.8,
        "mode": "superionic_battery",
        "params": {"specific_capacity_mAh_g": 170.0, "plateau_voltage_V": 3.45, "cycle_life": 6000},
        "growth": "Natural pegmatite triphylite mineral; hydrothermal & carbothermal solid-state synthesis",
        "what_it_is": [
            "Lithium Iron Phosphate (`LiFePO4`, or `LFP`) occurs naturally as the mineral **triphylite** in the **olivine** crystal family (orthorhombic space group Pnma—the exact same crystal structure as green peridot `[Mg,Fe]2SiO4` in Earth's mantle and Martian basalts!).",
            "Proposed as a battery cathode by John Goodenough's team in 1997 (2019 Chemistry Nobel Prize), LiFePO4 binds every oxygen atom inside ultra-strong, covalently locked tetrahedral `[PO4]3-` phosphate cages rather than loose layered cobalt/nickel oxides.",
            "Why does that crystal chemistry save lives in closed habitats (`USSA-304`)? Even if punctured or heated to 400 °C, `[PO4]3-` tetrahedra **refuse to release oxygen gas (`O2`)**—meaning an LFP crystal battery cannot fuel its own fire in an enclosed spacecraft!"
        ],
        "how_it_conducts": [
            "Strict 1D [010] Lithium-Ion Tunnels: Inside the orthorhombic olivine framework, edge-sharing LiO6 octahedra form straight, one-dimensional rails along the crystallographic b-axis (`[010]`), down which Li+ ions zip in and out with only a tiny 6.8% unit-cell volume change between `LiFePO4` (discharged) and `FePO4` (charged heterosite)—explaining why the crystal survives **5,000 to 10,000+ charge-discharge cycles** without cracking!",
            "Small-Polaron Fe2+/Fe3+ Hopping + Nanocarbon Skin: Because bulk `LiFePO4` has a 3.7 eV gap and sluggish Fe2+/Fe3+ polaron hopping (~10^-7 S/m), shrinking crystal size to ~100 nm along `[010]` and baking on a 2 nm conductive carbon skin gives instant high-rate electron + ion delivery.",
            "Flat Two-Phase Voltage Plateau (3.45 V vs. Li/Li+): Coexistence of `LiFePO4` and `FePO4` crystal phases locks output voltage rock-steady across 90% of discharge."
        ],
        "energy_and_light": [
            "10–15 Year Habitat & Lunar Microgrid Stationary Energy Storage: Zero cobalt, zero nickel, abundant iron + phosphorus chemistry (elements present right on Mars!), >95% round-trip energy efficiency, and extreme thermal abuse tolerance.",
            "Electrochromic Optical State Tracking: As Li+ exits `LiFePO4 -> FePO4`, optical absorption bands shift sharply, allowing researchers to watch single-crystal ion-phase fronts move live under X-ray and optical microscopy.",
            "Overall Function: Safest, longest-cycle-life intercalation crystal powering grid and habitat energy storage."
        ],
    },
    {
        "id": "CRYS-26",
        "name": "YBCO High-Temperature Cuprate Superconductor",
        "formula": "YBa2Cu3O_(7-delta)",
        "system": "Orthorhombic",
        "space_group": "Pmmm (Triple-Layered Oxygen-Deficient Perovskite)",
        "category": "Zero-Resistance (R = 0 Ω) Cryogenic Power Transmission, Compact Fusion & Radiation Shields",
        "accent": "#06b6d4",
        "bandgap_eV": 0.0,
        "sigma_S_m": "INFINITE DC below Tc = 93 K (d-Wave Cooper-Pair Condensate!)",
        "kappa_W_mK": 12.0,
        "eps_r": 1.0,
        "density": 6.38,
        "mohs": 5.0,
        "mode": "superconductor",
        "params": {"Tc_K": 93.0, "critical_field_T_at_20K": 45.0, "dc_resistance_ohm": 0.0},
        "growth": "Top-Seeded Melt-Growth (TSMG) single-domain pucks & IBAD/PLD epitaxial `REBCO` coated metal tapes",
        "what_it_is": [
            "Discovered in 1987 by Wu and Chu, Yttrium Barium Copper Oxide (`YBa2Cu3O_6.93`, or **YBCO**) was the first crystal in history to become a **superconductor above the 77 K boiling point of inexpensive liquid nitrogen** (`Tc = 93 K`, -180 °C)!",
            "Crystallizing in an orthorhombic triple-perovskite cell (`Pmmm`), YBCO stacks two-dimensional **copper-oxide (`CuO2`) planes** separated by yttrium spacers and 1D `Cu-O` charge-reservoir chains. Notice the dramatic role of crystal stoichiometry: oxygen-poor tetragonal `YBa2Cu3O6` is an **antiferromagnetic Mott insulator**, whereas adding oxygen to orthorhombic `YBa2Cu3O6.93` hole-dopes the `CuO2` planes into a `Tc = 93 K` superconductor!",
            "Notice how favorably deep space treats YBCO: passive shaded space structures beyond Earth orbit cool naturally to **40–70 K** without cryo-coolers—meaning YBCO operates in its superconducting state *passively* in deep-space shadow!"
        ],
        "how_it_conducts": [
            "Zero-Resistance d-Wave Cooper-Pair Superflow: Below 93 K, holes inside the 2D `CuO2` crystal planes bind into spin-singlet **Cooper pairs** with `d_(x^2-y^2)` orbital symmetry that condense into a single macroscopic quantum wavefunction. DC electrical resistance drops not merely low, but to **strictly zero (`< 10^-25 ohm·cm`)**—a persistent current induced in a superconducting YBCO ring flows for years with zero battery attached (storing magnetic energy `E = 0.5 * L * I^2`, `SMES`)!",
            "Meissner Expulsion & Quantum Flux Pinning: Type-II YBCO single-domain crystals trap quantized magnetic flux vortices (`Phi_0 = h / 2e`) on nanoscale Y2BaCuO5 precipitates—allowing a palm-sized chilled YBCO crystal puck to **stably levitate** heavy permanent magnets above or *underneath* itself in mid-air without active control!",
            "Strong c-Axis vs. ab-Plane Anisotropy: Supercurrents race along the `ab` (`CuO2`) crystal planes 30–50x more strongly than across the `c`-axis—requiring biaxially textured epitaxial crystal alignment on flexible `REBCO` tapes."
        ],
        "energy_and_light": [
            "20+ Tesla Compact Fusion Magnets (`SPARC`), Superconducting Magnetic Energy Storage (`SMES`) & Space Radiation Shields: Epitaxial `REBCO`/YBCO tapes sustain >20 Tesla magnetic fields at 20 K—shrinking tokamak fusion reactors 40x in volume and enabling lightweight active magnetic shields to deflect lethal solar proton storms away from deep-space habitats!",
            "Single-Photon Nanowire Detectors & THz Josephson Emission: Superconducting nanowires detect single infrared photons from Mars optical links with >95% efficiency (`SNSPD`s)!",
            "Overall Function: Lossless DC electrical conductor, magnetic-energy storage crystal, and high-field fusion/space-shield magnet material."
        ],
    },
    {
        "id": "CRYS-27",
        "name": "LSO:Ce & NaI:Tl Scintillator Crystals",
        "formula": "Lu2SiO5:Ce3+ & NaI:Tl+",
        "system": "Monoclinic (LSO) & Cubic (NaI)",
        "space_group": "C2/c (LSO:Ce) / Fm-3m (Rocksalt NaI:Tl)",
        "category": "Fast Gamma/Cosmic-Ray-to-Light Scintillation & Planetary Geochemical Mapping",
        "accent": "#34d399",
        "bandgap_eV": 6.4,
        "sigma_S_m": "1e-14 (Dense Wide-Gap Oxide/Halide Insulator)",
        "kappa_W_mK": 3.9,
        "eps_r": 11.5,
        "density": 7.40,
        "mohs": 5.8,
        "mode": "scintillator",
        "params": {"light_yield_photons_per_MeV": 30000, "decay_time_ns": 40.0, "emission_peak_nm": 420.0},
        "growth": "2,050 °C Czochralski iridium-crucible growth (LSO:Ce); Bridgman sealed-ampoule growth (NaI:Tl)",
        "what_it_is": [
            "When Robert Hofstadter added a pinch of thallium to cubic Sodium Iodide (`NaI:Tl`, 1948) and Melcher & Schweitzer later grew monoclinic Cerium-doped Lutetium Oxyorthosilicate (`Lu2SiO5:Ce`, 1992), they gave humanity crystal 'eyes' for high-energy nuclear and cosmic radiation.",
            "LSO:Ce packs lutetium (`Z = 71`, density `7.40 g/cm^3`—nearly solid steel density in a water-clear crystal!) into a monoclinic silicate framework (space group C2/c) doped with 0.15% Ce3+ ions, making it non-hygroscopic, rugged, and 6x faster than classic NaI:Tl.",
            "Orbital gamma-ray spectrometers (`Lunar Prospector`, `Mars Odyssey` GRS, `Psyche`) fly scintillator and Ge crystals to read the elemental fingerprint of entire planets from space—mapping buried Martian water-ice and lunar polar hydrogen without landing!"
        ],
        "how_it_conducts": [
            "Ionization Track -> Exciton Migration -> Parity-Allowed 5d->4f Flash: Dark LSO:Ce is an insulator (`6.4 eV`, `10^-14 S/m`). One 1 MeV gamma photon creates ~40,000 hot electron-hole pairs that thermalize and funnel into Ce3+ centers within picoseconds, emitting a `420 nm` violet burst in just **40 nanoseconds**!",
            "Zero Self-Absorption Window: Because Ce3+'s `5d -> 4f` Stokes-shifted emission (`2.95 eV`) sits far below the `6.4 eV` host bandgap, centimeter-thick blocks stay completely transparent to their own light flash.",
            "Intrinsic Lu-176 Calibration Tick: Natural lutetium contains 2.6% long-lived Lu-176 (half-life 38 billion years), providing a built-in low-rate internal calibration reference."
        ],
        "energy_and_light": [
            "~8.9% Direct Ionizing-Radiation-to-Blue-Light Conversion (~30,000 Photons/MeV; ~38,000 in NaI:Tl & >63,000 in LaBr3:Ce!): Coupled to millimeter silicon photomultipliers, LSO:Ce enables 200-picosecond Time-of-Flight medical PET cancer imaging and compact deep-space crew radiation storm monitors.",
            "Indirect Nuclear-Photovoltaic Micro-Batteries: Wrapping a beta/alpha radioisotope around a radiation-hard oxide scintillator + wide-gap GaInP photovoltaic cell converts nuclear decay -> visible light -> decade-long sensor power while protecting the semiconductor diode from direct radiation lattice displacement!",
            "Overall Function: Ultra-fast high-density converter turning invisible gamma and cosmic rays into bright, countable flashes of light."
        ],
    },
    {
        "id": "CRYS-28",
        "name": "Strontium Aluminate Persistent-Glow Crystal",
        "formula": "SrAl2O4 : Eu2+, Dy3+",
        "system": "Monoclinic",
        "space_group": "P2_1 (Polar Stuffed-Tridymite Framework)",
        "category": "12-Hour 'Optical Electron-Trap Battery' for Zero-Power Emergency Habitat Lighting",
        "accent": "#84cc16",
        "bandgap_eV": 6.5,
        "sigma_S_m": "1e-14 (Thermally Assisted Conduction-Band Detrapping)",
        "kappa_W_mK": 2.8,
        "eps_r": 9.5,
        "density": 3.56,
        "mohs": 6.5,
        "mode": "persistent_luminescence",
        "params": {"emission_peak_nm": 520.0, "afterglow_hours": 12.0, "trap_depth_eV": 0.65},
        "growth": "1,350–1,500 °C reducing-atmosphere (H2/N2) solid-state crystallization + boric-acid flux",
        "what_it_is": [
            "Can a crystal literally **store light like a rechargeable battery** and shine all night long with zero wires, zero batteries, and zero radioactivity? Yes! Discovered in 1996 by Matsuzawa et al., monoclinic **Strontium Aluminate co-doped with Europium and Dysprosium (`SrAl2O4:Eu2+,Dy3+`)** is 10x brighter and glows 10x longer than classic zinc-sulfide glow-in-the-dark phosphors!",
            "Its crystal framework mimics stuffed tridymite (`[AlO4]` corner-sharing tetrahedra creating wide channels holding Sr2+ ions in non-centrosymmetric monoclinic group P2_1). Notice the clever **two-ion teamwork**: `Eu2+` is the *light emitter*, while `Dy3+` is the *electron storage vault*!",
            "Ten minutes of cabin LED or sunlight charges the crystal to glow visibly in dark-adapted eyes for **10 to 16+ hours**—and recharge indefinitely for decades without chemical wear!"
        ],
        "how_it_conducts": [
            "Photo-Ionization & 0.65 eV Electron-Trap Storage: Absorbing blue/UV light (<450 nm) excites an `Eu2+` 4f7 electron into the 5d state and right into the `SrAl2O4` conduction band (leaving `Eu3+`), where nearby `Dy3+` / oxygen-vacancy traps capture and hold the electron (`Dy3+ + e- -> Dy2+`) inside a **~0.65 eV deep energy well**!",
            "Ambient Room-Temperature Thermal Detrapping Conduction: Why 0.65 eV? Because at 300 K room temperature (`k_B T ~ 0.026 eV`), gentle thermal lattice vibrations slowly kick trapped electrons back up into the conduction band one trickle at a time over 12 hours! (Cool the crystal in liquid nitrogen at 77 K and the glow *freezes* completely; warm it back up and the stored light pours right back out!)",
            "Elastic Mechanoluminescence Bonus: Because `P2_1` is non-centrosymmetric/piezoelectric, flexing `SrAl2O4:Eu2+,Dy3+` also dumps trapped electrons mechanically—flashing bright green at `520 nm`!"
        ],
        "energy_and_light": [
            "Zero-Power Spacecraft Blackout Egress & Airlock Hatch Markers: Used on aircraft floor strips, submarine hatches, and ideal for `HERA`/`CHAPEA`/lunar habitats (`USSA-402`): if a sudden main-bus short plunges the habitat into pitch darkness, `SrAl2O4:Eu,Dy` strips along airlock handles, O2 masks, and manual breaker switches shine at `520 nm` (peak human scotopic/mesopic night-vision sensitivity!) for 12 hours using **0.0 watts** of emergency battery power!",
            "Optical Dosimetry & Ultrasonic Deep-Tissue Bio-Imaging: Infrared 980 nm laser pulses can also photostimulate deep traps on demand.",
            "Overall Function: Rechargeable solid-state 'optical capacitor' storing ambient light in crystal electron traps for all-night zero-power illumination."
        ],
    },
    {
        "id": "CRYS-29",
        "name": "Magnetite & Yttrium Iron Garnet (YIG)",
        "formula": "Fe3O4 (Magnetite) & Y3Fe5O12 (YIG)",
        "system": "Cubic",
        "space_group": "Fd-3m (Inverse Spinel) / Ia-3d (Ferrimagnetic Garnet)",
        "category": "Zero-Electron-Flow Spin-Wave (Magnon) Conduction & One-Way Laser Faraday Optical Isolators",
        "accent": "#f97316",
        "bandgap_eV": 2.8,
        "sigma_S_m": "2.5e4 (Fe3O4 Polaronic) vs. 1e-12 (YIG Pure Spin Insulator!)",
        "kappa_W_mK": 7.4,
        "eps_r": 15.0,
        "density": 5.17,
        "mohs": 6.8,
        "mode": "magnonic_faraday",
        "params": {"faraday_rotation_deg_cm": 220.0, "magnon_damping_alpha": 3e-5},
        "growth": "Natural lodestone octahedra (Fe3O4); PbO-PbF2 molten flux & LPE thin films (YIG)",
        "what_it_is": [
            "What if a crystal could transmit microwave signals, logic waves, and heat **using pure magnetic spin waves ('magnons') without moving a single electron**—eliminating Joule `I^2*R` resistance heating? Comparing natural **Magnetite** (`Fe3O4`, humanity's original lodestone compass crystal!) against synthetic **Yttrium Iron Garnet (`Y3Fe5O12`, YIG)** reveals two opposite marvels of magnetic crystallography!",
            "In cubic inverse-spinel Magnetite (`Fe3+[Fe2+Fe3+]O4`), rapid electron hopping between mixed-valence Fe2+ and Fe3+ on octahedral sites makes it a shiny black half-metallic conductor above its famous 120 K Verwey charge-ordering transition.",
            "In cubic YIG (`Y3Fe5O12`), *every* iron ion is purely trivalent `Fe3+` (3 octahedral antiparallel to 2 tetrahedral = net ferrimagnetic moment)—shutting off electron hopping completely while achieving the **lowest magnetic damping (`alpha ~ 3 x 10^-5`) of any crystal known to science**!"
        ],
        "how_it_conducts": [
            "Magnon (Spin-Wave) Information & Spin-Seebeck Conduction in YIG: Because YIG is an electrical insulator (`E_g ~ 2.8 eV`, `sigma ~ 10^-12 S/m`), zero electrons flow; instead, precessing `Fe3+` magnetic moments pass angular momentum neighbor-to-neighbor across centimeters as low-loss **magnons**! Even wilder: applying a temperature gradient across YIG drives a pure magnon spin current that generates electrical voltage in a thin platinum contact strip (**Spin Seebeck Effect**)!",
            "Non-Reciprocal Faraday Magneto-Optic Rotation: Infrared light (1,100–5,000 nm) passing through magnetized YIG (or Bismuth-doped BIG / Terbium Gallium Garnet `TGG` for 1,064 nm) has its polarization rotated in the *same absolute clock direction* regardless of whether light travels forward or backward—breaking time-reversal symmetry!",
            "Magnetite Biomineralization: Magnetotactic bacteria and migratory animals grow nanoscale single-domain `Fe3O4` crystal chains as biological geomagnetic compasses."
        ],
        "energy_and_light": [
            "One-Way 'Optical Diodes' Protecting Every High-Power Space Laser (Faraday Isolators): Without a YIG or TGG Faraday rotator crystal at its output, back-reflected laser light from an optical fiber or target shoots back into the master laser oscillator and destroys it! Faraday crystals let 99% of forward laser light exit while diverting 99.99% of dangerous back-reflections.",
            "Tunable GHz Satellite Microwave YIG Sphere Filters & Ultra-Low-Power Magnonics: Polished 0.5 mm YIG crystal spheres tune clean microwave receiver frequencies from 2 to 50 GHz linearly with magnetic field.",
            "Overall Function: Champion low-loss spin-wave (magnon) crystal and non-reciprocal optical check-valve protecting coherent laser systems."
        ],
    },
    {
        "id": "CRYS-30",
        "name": "Rutile Titanium Dioxide & Chalcopyrite",
        "formula": "TiO2 (Rutile) & CuIn_(1-x)Ga_xSe2 (CIGS)",
        "system": "Tetragonal",
        "space_group": "P4_2/mnm (Rutile) / I-42d (Chalcopyrite)",
        "category": "Solar Photoelectrochemical Water Splitting (H2 Fuel!) & Flexible Thin-Film Space Solar",
        "accent": "#eab308",
        "bandgap_eV": 3.03,
        "sigma_S_m": "1e-10 stoichiometric -> 1e2 oxygen-deficient n-type TiO_(2-x)",
        "kappa_W_mK": 8.5,
        "eps_r": 115.0,
        "density": 4.23,
        "mohs": 6.5,
        "mode": "photovoltaic",
        "params": {"sq_limit_pct": 33.1, "practical_eff_pct": 23.6},
        "growth": "Verneuil flame-fusion single-crystal rutile boules; co-evaporated CIGS chalcopyrite space foils",
        "what_it_is": [
            "Representing the **Tetragonal** crystal system in optics and solar chemistry, **Rutile (`TiO2`, space group P4_2/mnm)** packs edge-sharing [TiO6] octahedra into chains with a dazzling refractive index (`n_e = 2.903`, higher than diamond's `2.42`!) and huge birefringence (`0.287`). In 1972, Akira Fujishima and Kenichi Honda illuminated a single crystal of n-type Rutile `TiO2` in water with UV light and split `H2O` directly into **clean Hydrogen (`H2`) rocket/fuel-cell gas and breathable Oxygen (`O2`)** ('Honda-Fujishima Effect')!",
            "Its tetragonal semiconductor cousin **Chalcopyrite (`Cu(In,Ga)Se2`, CIGS, space group I-42d)** orders copper, indium/gallium, and selenium onto a doubled zincblende superlattice with tunable bandgap (`1.04–1.68 eV`).",
            "CIGS holds records among radiation-hard flexible space solar blankets—surviving intense electron/proton belts with minimal degradation!"
        ],
        "how_it_conducts": [
            "Colossal Static Permittivity & Polaron Conduction in Rutile (`eps_c ~ 170, eps_a ~ 86`): Slight oxygen loss (`TiO_(2-x)`) donates Ti3+ 3d electrons that conduct as polarons while giant dielectric screening separates photo-excited charges at liquid-solid interfaces without corroding the crystal!",
            "Self-Passivating Grain Boundaries in Tetragonal CIGS: Unlike brittle III-V wafers, copper-poor surfaces on CIGS microcrystals repel majority holes from grain boundaries, enabling **23.6% solar conversion efficiency** on paper-thin flexible stainless-steel or polyimide space foils.",
            "Phonon & Optical Dispersion: Rutile's high refractive index and dispersion create brilliant rainbow fire while blocking UV below 410 nm."
        ],
        "energy_and_light": [
            "Solar Artificial Photosynthesis (Splitting Martian/Lunar Ice Water Into H2 + O2): Wide-gap `TiO2` photoanodes (and Dye-Sensitized / Perovskite-coated `TiO2` mesoporous scaffolds) use solar photons to drive uphill chemical oxidation (`2H2O -> O2 + 4H+ + 4e-`)—storing solar energy directly inside storable chemical fuel (`H2`) for lunar night fuel cells (`USSA-304`)!",
            "Radiation-Resilient Roll-Out Space Solar Wings (CIGS): Deployed on JAXA's *IKAROS* interplanetary solar-sail craft and orbital cubesats.",
            "Overall Function: Benchmark photocatalytic water-splitting crystal (`TiO2`) and radiation-hard flexible thin-film solar crystal (`CIGS`)."
        ],
    },
    {
        "id": "CRYS-31",
        "name": "Kyanite & Rubrene (Triclinic Crystal System Exemplars)",
        "formula": "Al2SiO5 (Kyanite) & C42H28 (Triclinic Single-Crystal Rubrene)",
        "system": "Triclinic",
        "space_group": "P-1 (Kyanite — Lowest-Symmetry Triclinic Pinacoidal) & Cmca/Triclinic Rubrene",
        "category": "Extreme Directional Anisotropy, Organic Triplet-Fission Photon Multiplication & Flexible FETs",
        "accent": "#60a5fa",
        "bandgap_eV": 2.2,
        "sigma_S_m": "Kyanite: 1e-14 Insulator | Single-Crystal Rubrene: ~20–40 cm^2/V·s Hole Mobility!",
        "kappa_W_mK": 14.0,
        "eps_r": 7.8,
        "density": 3.60,
        "mohs": 5.0,
        "mode": "triplet_fission_photonic",
        "params": {"singlet_fission_quantum_yield_pct": 195.0, "anisotropy_mohs_range": "4.5 along c vs 7.0 across c"},
        "growth": "High-pressure metamorphic blades (Kyanite); Physical Vapor Transport (PVT) molecular single crystals (Rubrene)",
        "what_it_is": [
            "No comprehensive crystal compendium is complete without the **7th crystal system: Triclinic**—where all three axes have unequal lengths (`a != b != c`) and **none** of the inter-axial angles equal 90° (`alpha != beta != gamma != 90°`)! In mineralogy, deep-blue **Kyanite (`Al2SiO5`, triclinic space group P-1)** demonstrates crystal anisotropy more dramatically than almost any solid on Earth: scratch a Kyanite blade *parallel* to its long c-axis with a steel pocketknife and it gouges easily (`Mohs 4.5`); turn the knife 90° *across* the exact same crystal face and steel cannot scratch it at all (`Mohs 7.0`, quartz-hard)!",
            "In optoelectronics, low-symmetry molecular single crystals like **Rubrene** and **Tetracene/Pentacene** (triclinic/orthorhombic pi-stacked polyacene crystals) showcase the 4th chemical bonding class (**van der Waals molecular crystals**)—unlocking a quantum trick called **Singlet Exciton Fission**!",
            "Together, Kyanite and pi-stacked molecular crystals illustrate how low-symmetry crystal packing steers mechanical, thermal, and excitonic energy along strictly preferred 1D/2D rails."
        ],
        "how_it_conducts": [
            "Refractory Aluminum-Octahedra Chains vs. Pi-Orbital Wavefunction Overlap: Kyanite's dense chains of edge-sharing `[AlO6]` octahedra conduct heat briskly (`~14 W/m·K`) while blocking electricity completely (`E_g ~ 6.2 eV`, high-voltage porcelain spark-plug heritage!). Conversely, in vapor-grown single-crystal Rubrene, overlapping carbon pi-orbitals along the stacking axis let holes glide at **20–40 cm^2/V·s**—40x faster than amorphous organic plastics and surpassing amorphous silicon!",
            "Singlet-to-Two-Triplet Quantum Multiplication: In silicon solar cells, a high-energy blue photon (`2.6 eV`) wastes everything above `1.12 eV` as heat. In Tetracene/Rubrene crystals, `1` absorbed blue singlet exciton (`S1 ~ 2.3 eV`) splits in picoseconds into **2** spin-triplet excitons (`2 x T1 ~ 1.15 eV` each)—approaching **200% internal exciton quantum yield**!",
            "Reverse Process — Triplet-Triplet Annihilation Upconversion: Two low-energy infrared triplets collide inside a Rubrene crystal to emit **one higher-energy visible yellow-orange photon**!"
        ],
        "energy_and_light": [
            "Breaking the 33% Silicon Solar Ceiling via Singlet-Fission Crystal Top-Layers: Coating a standard `1.12 eV` monocrystalline silicon cell (`CRYS-09`) with a nanometer tetracene/pentacene molecular crystal layer turns every 1 blue photon into **2** electron-hole pairs injected into silicon—pushing the theoretical single-junction thermodynamic limit from **33.3% up to ~44–45%**!",
            "Low-Power Infrared-to-Visible Night-Vision Upconversion Films: Converts dim near-infrared starlight/laser beacons into visible glow under milliwatt unconcentrated light (unlike nonlinear BBO which requires megawatt pulsed lasers).",
            "Overall Function: Archetype of triclinic directional crystal physics and 2-for-1 quantum exciton multiplication/upconversion."
        ],
    },
    {
        "id": "CRYS-32",
        "name": "CVD Single-Crystal Diamond (Boron & NV- Doped)",
        "formula": "C (sp3) : B / NV-",
        "system": "Cubic",
        "space_group": "Fd-3m (Diamond Cubic, Point Group m-3m)",
        "category": "Champion 2,200 W/m·K Phonon Heat Spreader, 50-Year Betavoltaic Cell & Room-Temp Quantum Light",
        "accent": "#facc15",
        "bandgap_eV": 5.47,
        "sigma_S_m": "1e-16 Undoped -> >1e3 Boron-Doped Semiconductor",
        "kappa_W_mK": 2200.0,
        "eps_r": 5.7,
        "density": 3.51,
        "mohs": 10.0,
        "mode": "betavoltaic_quantum_emitter",
        "params": {"nv_zero_phonon_line_nm": 637.0, "thermal_to_copper_ratio": 5.5, "lifespan_years": 50.0},
        "growth": "Microwave Plasma Chemical Vapor Deposition (MPCVD, CH4/H2) & HPHT synthesis",
        "what_it_is": [
            "Capping our 32-crystal compendium is synthetic electronic-grade **Single-Crystal Diamond**: pure carbon atoms locked into the stiffest, shortest 3D tetrahedral `sp3` covalent lattice in bulk nature (`1.54 Å` bond length, Mohs 10.0). Grown atom-by-atom inside a glowing microwave hydrogen-methane plasma (`MPCVD`) with <1 ppb nitrogen background, engineered single-crystal diamond unites extreme thermal, electrical, nuclear, and quantum-optical physics in a single stone.",
            "When pure, diamond is water-clear from 225 nm UV all the way across the visible, infrared, and microwave spectrum (making it the sole window material capable of passing 1-megawatt gyrotron heating beams into fusion plasmas!).",
            "When engineered with a single Nitrogen atom adjacent to a lattice Vacancy (`NV-` color center), diamond hosts a room-temperature optically readable quantum spin qubit!"
        ],
        "how_it_conducts": [
            "Nature's Fastest Bulk Heat Conductor (~2,200 W/m·K — 5.5x Copper, >3,300 W/m·K in isotopically pure 12C!): Light carbon nuclei + ultra-stiff covalent springs give diamond a Debye temperature of ~2,230 K and sound velocity of 18 km/s! Acoustic phonons race across diamond wafers 5.5x faster than free electrons carry heat in copper—while blocking DC electricity completely (`10^-16 S/m`)!",
            "Ultra-Wide-Bandgap Boron Semiconductor (`E_g = 5.47 eV`, `>10 MV/cm` Breakdown): Boron-doped p-type diamond diodes withstand intense cosmic-ray/neutron fluences and 500+ °C temperatures without leakage.",
            "Optical Spin-Triplet Readout (`637 nm`): Pumping an `NV-` center with green `532 nm` light produces spin-dependent red fluorescence (`637 nm` zero-phonon line + vibronic sideband) whose intensity reveals nanotesla magnetic fields, megapascal pressures, and millikelvin local temperatures!"
        ],
        "energy_and_light": [
            "50-to-100-Year Betavoltaic Trickle Micro-Batteries (`14C` / `63Ni` Diamond Diodes): Coupling low-energy beta-emitting Carbon-14 (5,730-year half-life, safely encapsulated inside non-radioactive outer diamond armor!) or Nickel-63 to a synthetic diamond Schottky junction converts nuclear beta decay directly into continuous **microwatt** DC power for **50+ years**—powering permanent lunar crater Waypoint beacons (`USSA-100`), deep-space black-box clocks, and lifelong medical implants!",
            "GPS-Free Quantum Vector Magnetometry & Single-Photon Sources: Millimeter NV-diamond sensors map crustal magnetic anomalies for autonomous planetary navigation (`USSA-104`) and emit true anti-bunched single photons on demand at room temperature.",
            "Overall Function: Ultimate phonon heat spreader, multi-decade nuclear micro-battery semiconductor, and room-temperature quantum photonic crystal."
        ],
    },
]
