# Chapter 13 editor log: chapter reader's flags

Chapter editor, 2026-11-15. Flags: `work/ch13/flags_chapter.json` (17: 0 errors, 6 should-fix,
11 suggestions). Working copy: `sandboxes/c13` (Chapters 0–13 merged). Decisions as set by the
orchestrator for this pass; edits minimal (`agents/editor.md`).

Counts: **accepted 14** (C1–C5, C7–C10, C13–C16, and C6 for Chapter 13 with no change needed),
**rejected 0**, **deferred 2** (C11, C12 to the part editor, with the notation batch), **left 1**
(C17, for the Chapter 14 reader).

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| C1 | accept | The opener was still the stub. | `ch13_opener.tex`: "Why it matters" (69 words) on the glow of hot bodies from \val{s132-Tcmb} K (space) to \val{s132-Trig} K (Rigel), the dark lines naming sodium, and electrons returning from a crystal in sharp beams; "Before you start" (61 words) with nine prerequisites by `\ref` (0.1, 0.2, 0.3, 1.2, 1.4, 2.3, 4.4, 11.1, 12.2). The outline's "elements of the Sun" narrowed to sodium, the only element the chapter sources. |
| C2 | accept | The air–vacuum fraction was explained in 13.1 and again in 13.3. | 13.3, first subsection: the explanation replaced by a clause citing Section 13.1 ("shorter than in vacuum by the fraction of Section 13.1"); the sentence on vacuum wavelengths for frequencies and photon energies kept. |
| C3 | accept | Near-duplicate items. | 13.3's `prc-ch13-dis-vacuum` kept (it works from the level wavenumbers). 13.1's `chl-ch13-wav-medium` (c) given a new job: how many wavelengths fit into a 10.0 µm layer of the material and of vacuum (25.5 against 17.0), which uses 1/λ as a count per length; solution and keys `s131-c3-thick`, `-thick-cm`, `-nmat`, `-nvac` added in `ch13_01.py`. |
| C4 | accept | Two precisions of h, k_B, c in the chapter. | `ch13_03.py`: h, k_B and c printed to four figures (6.626, 1.381, 2.998); the Worked example's k_BΘ_E and P13 copper item now computed from the printed constants (1.616 and 3.176 × 10⁻²⁰/10⁻²¹ J); results unchanged (24.4 THz, 814 cm⁻¹; 4.79 THz, 160 cm⁻¹). `ch13_04.py`: the Math note's 6.6 and 9.1 printed as 6.626 and 9.109, so h and m_e have one printing in the section; the powers of ten are unchanged. |
| C5 | accept | "The yellow sodium line" meant 589.0 nm in 13.1 and 589.6 nm in 13.2. | 13.3 now says the shorter line (588.9950 nm) is the stronger (registry intensities 1000 and 500). 13.1: "the stronger yellow sodium line" in the misconception, the wavenumber paragraph, P13 X-ray (b) and the Challenge; 13.2 P13 threshold (a): "the weaker of the two yellow sodium lines, at 589.6 nm". The labels D1 and D2 are not printed anywhere in the chapter, so stronger/weaker names the line without a new label. |
| C6 | accept (no change in Ch. 13) | ħ is printed 1.055 × 10⁻³⁴ J s in 13.2 and 13.4, as decided. | None in Chapter 13. Follow-up outside these files: 14.3 and 14.4 print 1.0546; their editors should switch to 1.055 unless a chain needs more figures. |
| C7 | accept | Later sections cited only by section. | 13.2: ν = c/λ to `eq-ch13-wav-light`, ω to `eq-ch13-wav-omega`. 13.3: ν̃ = 1/λ to `eq-ch13-wav-wavenumber`, the photon to `eq-ch13-pho-photon`, Planck's mean energy to `eq-ch13-pho-mean` (C8), and the Dulong–Petit limit to `eq-ch13-dis-dulong` (so that label is now cited, where the high-temperature limit reaches 3R). 13.4: photon momentum to `eq-ch13-pho-momentum`, k to `eq-ch13-wav-k`. Every numbered Chapter 13 equation is now cited. Cited as `Eq.~\ref` (house style; the book uses no `\eqref`). |
| C8 | accept | 13.3 restated 13.2's numbered equation as a display. | Display removed; "each vibration then holds Planck's mean energy ⟨E⟩ of Eq. (eq-ch13-pho-mean)". The Challenge keeps its inline formula. |
| C9 | accept | The RT-to-k_BT switch was explained twice. | 13.3 Math note: the per-mole clause dropped; it cites the Boltzmann factor of 11.1 only. 13.2 keeps the explanation. |
| C10 | accept | Section 2.3's puzzle was resolved in 13.2 and claimed unexplained in 13.3. | 13.2's sentence kept. 13.3: "which Section 13.2 traced to Planck's steps" added to the 2.3 sentence; "stated the fact without explaining it" now refers to 4.4 alone. |
| C11 | defer (part editor) | Notation decision (L for the string length against the screen distance). | None. The two uses are in different sections, and 13.4 says the meaning in words ("a screen at a distance L"). |
| C12 | defer (part editor) | Notation decision (q as the series ratio). | None; q is used only inside the Challenge and its solution, with its meaning stated there. In the notation batch. |
| C13 | accept | Three room temperatures (300, 298, 298.15 K). | Room temperature is 298 K throughout: 13.2's dark box (`T_ROOM` 300 → 298 K; the classical visible energy stays 0.53 J m⁻³ and 1.6 times the Sun's, Planck's share becomes 6.6 × 10⁻³¹, P13 limits (c) 48.3 µm) and 13.3's k_BT sentence and the Hα item (new key `s133-Troom`; RT = 2.478 kJ mol⁻¹, ratio 73 unchanged). 298.15 K stays for the JANAF rows (standard temperature). |
| C14 | accept | Cu Kα1 at three precisions and two units. | One unit (nm): 13.1 P13 X-ray prints 0.15406 nm (was 0.1540593), 13.4 prints 0.15406 nm (was 154.06 pm, key `s134-xr-nm`), five figures because 13.4's 8,048 eV needs them; 0.154 nm stays in 13.1's prose. |
| C15 | accept | Diffractometers named before diffraction is defined. | 13.1 text and P13 X-ray: "X-ray instruments that locate the atoms in crystals" instead of "diffractometer". |
| C16 | accept | 13.4 redefined h and ħ. | 13.4: "where h is the Planck constant and" dropped; "ħ = h/2π" replaced by "the reduced Planck constant ħ of Section 13.2"; p = mv kept. |
| C17 | leave | For the Chapter 14 reader (14.2's opening repeats 13.4). | None. |

**Notation batch** (`work/ch13/notation_proposals_ch13.md`): deferred whole to the part editor,
including the decision for the editor-in-chief on ° for angles. No symbol was changed here.

**Questions for the part editor and the editor-in-chief**

1. C11: keep *L* for the string length (as 15.1's box) and write 13.4's screen distance in words,
   or give the screen distance another letter?
2. C12: *r* (or e^(−x) written out) for the ratio of the geometric series in C13.2, since *q* is
   the partition function of Part V?
3. The notation batch as a whole, and ° for angles (13.1, 13.4) against notation.md §1.
4. C6 follow-up: 14.3 and 14.4 to print ħ as 1.055 × 10⁻³⁴ J s.

**Checks.** Compute scripts 13.1–13.4 rerun with all assertions passing; `si_comma_check` 0 hits;
prose_stats: 13.1 1.7, 13.2 0.3, 13.3 0.5, 13.4 0.6 colons per 1,000 words, at most one short
opener per section. Build results below.
