# Blind verification sample: 40 locked rows of the Indonesian term base

Drawn at random (seed 20261126) from 100 rows with status "approved; verified"; English term and chosen form only.

**Sampling frame (stated 2026-11-26 by ID-R, after the external review IDR-07; the sample is unchanged).** The frame
was every table row of sections A–F of `spec/termbase_id_pilot.md` version 0.1 (SHA-256
`7922566c7638b196fc967cc27ae3119d0f3910496b33b715b55ad78b16431d78`, git blob `970a52cb`, commit `540b7c7c`) whose
Status cell is exactly "approved; verified": 100 rows (A 33, B 23, C 10, D 14, E 8, F 12), in file order. Python 3.12
`random.seed(20261126); random.sample(frame, 40)` reproduces the 40 rows below in this order (rerun by ID-R). The term
base counted 106 locked rows: the 6 locked rows of section G (feature names), whose Status cells carry evidence after
the status ("approved; verified (UT 11, …)"), did not match and were not in the frame: Chapter summary *Rangkuman
Bab*, Worked example *Contoh Soal*, Answer (step) *Penyelesaian*, Contents; Index *Daftar Isi; Indeks*, Figure; Table;
Equation *Gambar; Tabel; Persamaan*, Section; Chapter; Part *Subbab; Bab; Bagian*. The result therefore speaks for
the 100 rows of A–F only.

| # | English | Indonesian (chosen) |
| --: | --- | --- |
| 1 | energy of reaction (10.4's general phrase) | energi reaksi |
| 2 | ideal gas | gas ideal |
| 3 | order of reaction | orde reaksi |
| 4 | Standard atmosphere | Atmosfer standar |
| 5 | eV | elektronvolt |
| 6 | intermediate | zat antara |
| 7 | uncertainty, stated uncertainty | ketidakpastian; ketidakpastian yang dinyatakan |
| 8 | absolute (thermodynamic) temperature | suhu mutlak |
| 9 | J, kJ | joule, kilojoule |
| 10 | inhibition | inhibisi |
| 11 | K | kelvin |
| 12 | undergraduate; two-semester course | mahasiswa sarjana (S1); mata kuliah dua semester |
| 13 | repository | repositori |
| 14 | half-life | waktu paruh |
| 15 | troposphere; upper troposphere | troposfer; troposfer atas |
| 16 | ice bath | penangas es |
| 17 | concentration | konsentrasi |
| 18 | Boltzmann constant | Tetapan Boltzmann |
| 19 | transition state | keadaan transisi |
| 20 | Elementary charge | Muatan elementer |
| 21 | Vacuum permittivity | Permitivitas vakum |
| 22 | smog (practice item label only) | asbut |
| 23 | ozone | ozon |
| 24 | methane | metana |
| 25 | The same in electron volts | Sama, dalam elektronvolt |
| 26 | reversible (step) | satu tahap reversibel |
| 27 | activity | aktivitas |
| 28 | reaction mechanism | mekanisme reaksi |
| 29 | catalyst | katalis |
| 30 | m, cm, nm, μm; kg | meter, sentimeter, nanometer, mikrometer; kilogram |
| 31 | flame | nyala api |
| 32 | Thermal energy as a wavenumber | Energi termal sebagai bilangan gelombang |
| 33 | endothermic / exothermic (step) | endotermik / eksotermik |
| 34 | hydroxyl radical | radikal hidroksil |
| 35 | straight line | garis lurus |
| 36 | biophysics; materials science | biofisika; ilmu material |
| 37 | dose (of a drug) | dosis |
| 38 | reaction coordinate | koordinat reaksi |
| 39 | reaction rate, rate of reaction | laju reaksi |
| 40 | rate-determining step | tahap penentu laju |
