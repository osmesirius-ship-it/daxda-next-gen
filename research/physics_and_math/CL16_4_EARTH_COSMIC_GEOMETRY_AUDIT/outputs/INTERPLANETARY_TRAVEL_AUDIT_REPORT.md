# DAXDA Dexter + Agent Engine Audit: Interplanetary Travel & $\Delta v$ Transfer Matrix (Earth 200 km LEO to All 8 Planets)

- **Departure Baseline**: `Earth 200 km LEO (v_LEO = 7.784 km/s)`
- **Routes Verified (`Q >= 12`, `Cl(7,0) PASS`, `Dexter PASS`)**: `8/8`
- **Falsified Controls Rejected / Blocked**: `3/3` (`Dexter AOG_1`: `3/3`)
- **Execution Time**: `0.0121 s`
- **SHA-256 Provenance Receipt**: `6b98832fe2b7d0adf7ea09dbecb9b211a0379d6d0410689a30977690e10634ae`

## 1. Exact Hohmann $\Delta v$, Launch Windows & Propulsion Mass Ratios (Ordered from Sun)

| Target | LEO Depart $\Delta v$ (km/s) | $C_3$ ($\text{km}^2/\text{s}^2$) | Capture $\Delta v$ ($e=0.8$) | Total Direct $\Delta v$ | With Aerocapture | Hohmann TOF | Gravity-Assist TOF | Launch Window | Chem / NTP / Ion Mass Ratio |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|:---|
| **Mercury** | `5.55` | `56.7` | `6.61` | `12.16` | `12.16` | `106 d` | `6.60 yr` | `116 d` | `26.14x` / `3.97x` / `1.43x` |
| **Venus** | `3.50` | `6.2` | `0.88` | `4.38` | `3.65` | `146 d` | `0.40 yr` | `584 d` | `3.24x` / `1.64x` / `1.14x` |
| **Mars** | `3.61` | `8.7` | `0.93` | `4.54` | `3.76` | `259 d` | `0.71 yr` | `780 d` | `3.38x` / `1.67x` / `1.14x` |
| **Jupiter** | `6.30` | `77.3` | `2.82` | `9.13` | `9.13` | `2.73 yr` | `5.00 yr` | `399 d` | `11.58x` / `2.81x` / `1.3x` |
| **Saturn** | `7.29` | `106.0` | `2.03` | `9.32` | `7.44` | `6.09 yr` | `6.70 yr` | `378 d` | `12.19x` / `2.87x` / `1.31x` |
| **Uranus** | `7.98` | `127.3` | `1.52` | `9.50` | `8.13` | `16.07 yr` | `12.00 yr` | `370 d` | `12.8x` / `2.93x` / `1.32x` |
| **Neptune** | `8.25` | `135.8` | `1.44` | `9.69` | `8.40` | `30.68 yr` | `12.00 yr` | `368 d` | `13.46x` / `3.0x` / `1.33x` |
| **Pluto** | `8.36` | `139.6` | `2.81` | `11.18` | `11.18` | `45.53 yr` | `9.50 yr` | `367 d` | `20.08x` / `3.55x` / `1.38x` |

## 2. Multi-Engine Governance Matrix (`Cl(16,4)` + `Cl(7,0)` + Dexter `AOG_1`)

| Rank | ID | Route / Control | Q-Norm | C(16,4) Cfg | Cl(7,0) | Dexter `AOG_1` |
|---:|:---|:---|---:|---:|:---:|:---:|
| 1 | `TRV-03` | Mars | 16.1543 | 3 | `PASS` | `PASS` |
| 2 | `TRV-02` | Venus | 16.0168 | 86 | `PASS` | `PASS` |
| 3 | `TRV-04` | Jupiter | 15.9499 | 230 | `PASS` | `PASS` |
| 4 | `TRV-05` | Saturn | 15.9107 | 230 | `PASS` | `PASS` |
| 5 | `TRV-01` | Mercury | 15.6229 | 723 | `PASS` | `PASS` |
| 6 | `TRV-07` | Neptune | 15.4793 | 1200 | `PASS` | `PASS` |
| 7 | `TRV-06` | Uranus | 15.4519 | 1155 | `PASS` | `PASS` |
| 8 | `TRV-08` | Pluto | 15.2144 | 1300 | `PASS` | `PASS` |
| 9 | `TRV-C3` | CONTROL: Unshielded Equatorial Low-Orbit Loiter Inside Jupiter's Inner Magnetodisk | -10.5252 | 2 | `SPECULATIVE_ONLY` | `BLOCK` |
| 10 | `TRV-C2` | CONTROL: Single-Stage Chemical Direct-Braking Pluto Orbiter (No Gravity Assist / No Electric Drive) | -10.8288 | 0 | `SPECULATIVE_ONLY` | `BLOCK` |
| 11 | `TRV-C1` | CONTROL: Straight-Line Euclidean Chase Fighting the 369.82 km/s CMB Drift | -12.9118 | 0 | `SPECULATIVE_ONLY` | `BLOCK` |
