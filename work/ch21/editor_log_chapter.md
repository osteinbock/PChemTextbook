# Chapter 21 editor log (chapter reader's flags)

Editor of Chapter 21, 2026-11-15. Working copy `sandboxes/k21`; flags from `work/ch21/flags_chapter.json`,
decisions as given in `work/prompts/part4_checks/ch21_editor.md`. Only Chapter 21's files were edited.

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| C1 | accept | The quadratic functions sit in the note under the table since 21.2's edit; 21.3 pointed to a column that does not exist | ch21_03.tex: "stand in the note under the character table (Table~\ref{tab-ch21-chr-c2v})" |
| C2 | accept | 21.3 printed the reduction formula a second time in another notation (*n*<sub>*i*</sub>, "species *i*") | ch21_03.tex: unnumbered display and its two definition sentences replaced by "The reduction formula, Eq.~\ref{eq-ch21-chr-reduce}, with *h* = … and the rows of Table~\ref{tab-ch21-chr-c2v}, gives"; *n*(Γ<sub>*i*</sub>) / *n*(A<sub>1</sub>) only. The class-weighting reminders in the Your turn and the methane challenge now cite Example~\ref{ex-ch21-chr-ammonia} instead of restating the rule |
| C3 | accept | The chapter is merged; 21.3 should cite 21.2's tables and equation by label | ch21_03.tex: Math note characters cite Table~\ref{tab-ch21-chr-c2v}; E × E reduced "with Eq.~\ref{eq-ch21-chr-reduce}"; "Table~\ref{tab-ch21-chr-c2v} gives them as …"; Your turn cites Table~\ref{tab-ch21-chr-c3v}. ch21_03_practice.tex: ammonia item and chloroform challenge use Table~\ref{tab-ch21-chr-c3v} (the chloroform challenge no longer reprints the C<sub>3v</sub> characters) |
| C4 | accept | Degeneracy required by symmetry is 21.2's (ch21_02.tex, the E-pair paragraph) | ch21_03.tex: the reasoning replaced by "Each E set holds two vibrations and each T<sub>2</sub> set three at one frequency (Section~\ref{sec-ch21-characters})"; the methane and ammonia consequence kept |
| C5 | accept | Figure 21.3 drew water upside down relative to Figures 21.1 and 21.4 | ch21_02.py writes `\wHy` negative (hydrogen atoms below oxygen, *z* up); the long description says "oxygen above the two hydrogen atoms and z up" and names the phase convention (positive lobes toward the viewer, right, up), the same 2p<sub>*z*</sub> phase as Figure 21.4 (positive lobe up). No data table (schematic) |
| C6 | accept | CH<sub>2</sub>Cl<sub>2</sub> was placed oppositely in the 21.2 and 21.3 items | 21.2's orientation kept (chlorine atoms in *yz*); ch21_03_practice.tex challenge now "Place it as there, with … the two chlorine atoms in the *yz* plane and the two hydrogen atoms in the *xz* plane"; ch21_03.py geometry changed to match (Γ<sub>vib</sub> 4A<sub>1</sub> + A<sub>2</sub> + 2B<sub>1</sub> + 2B<sub>2</sub> unchanged, asserted) |
| C7 | accept | 21.2's text already reduces ammonia's hydrogen 1s orbitals to A<sub>1</sub> + E | ch21_03_practice.tex: the item starts from 21.2's A<sub>1</sub> + E (Section~\ref{sec-ch21-characters}) and asks for the unnormalized a<sub>1</sub> combination, why every operation keeps it, and the nitrogen partners from Table~\ref{tab-ch21-chr-c3v}; solution rewritten to match (no reduction) |
| C8 | accept (link) | The same two solvents appear in the 21.2 and 21.3 sets with the same setting | ch21_03_practice.tex: the chloroform challenge names \ref{prc-ch21-chr-chloroform} and asks which species the vibrations other than the four bond stretches have; the dichloromethane challenge names \ref{prc-ch21-chr-dcm}. Solutions: bends A<sub>1</sub> + 2E from stretches 2A<sub>1</sub> + E; Γ<sub>vib</sub> of CH<sub>2</sub>Cl<sub>2</sub> contains the C–Cl stretches A<sub>1</sub> + B<sub>2</sub>. New keys `s213-chcl3-str-m`, `s213-chcl3-bend-m`, `s213-ch2cl2-ccl-m` (ch21_03.py, asserted) |
| C9 | accept | The summary dropped the *n* ≥ 3 condition and contradicted *S*<sub>1</sub> = *σ* | ch21_01.tex: "an improper axis $S_n$ with $n\geq3$" |
| C10 | accept | "Absent rather than weak" claimed more than the section can, against 21.3's own statement that forbidden bands still appear weakly | ch21_03.tex entry: the symmetric stretch "is missing from the infrared spectrum"; the phrase is gone |
| C11 | accept | The entry answered the misconception before the box stated it | ch21_03.tex entry: "The other vibrations still take place" and the dipole-stays-zero explanation removed; the box keeps both points |
| C12 | accept | Raman scattering was used before it was defined | ch21_03.tex entry, first use: "a Raman spectrum, which records light scattered by the molecules with its frequency lowered by that of a vibration" (no pointer) |
| C13 | not applied here | Chapter 22 (22.5); its editor has it | none |
| C14 | not applied here | Chapter 22 (22.5); its editor has it | none |
| C15 | not applied here | Chapter 22 (22.5); its editor has it | none |
| C16 | accept (Chapter 21 part) | Where the g/u rule is used again, cite 21.3; the use in Chapter 21 is the benzene solution. The 23.1 sentence the flag quotes is in Chapter 23, which I may not edit: the orchestrator or the Chapter 23 editor applies the suggested citation | ch21_03_solutions.tex (benzene): "(the g/u rule of Section~\ref{sec-ch21-selection})" |
| C17 | accept | The "before any energy" refrain closed four passages in 12 pages | Kept in the opener and in 21.1 (line 23); removed from 21.2's last paragraph (it now ends on A<sub>1</sub> + E of the hydrogen orbitals), from 21.3's orbital count ("before any energy is known") and from 21.3's degeneracy paragraph ("before any force constant is known") |
| C18 | accept | `\term{order}` shared the index entry of the reaction order | ch21_01.tex: `\opchemterm{order}\index{order!of a group}`; Chapter 10 untouched |
| C19 | accept | The citation pointed to 21.1's product in the other order | ch21_02.tex: cites Table~\ref{tab-ch21-pgr-c2v}, which holds both orders |
| C20 | accept | Decision: class names are notation and stay literal; numbers in prose keep `\val` | ch21_02.tex: C<sub>3v</sub> table header now 2*C*<sub>3</sub>, 3*σ*<sub>v</sub> (literal); class sizes in prose and in the reduction sums keep their `\val` form; 21.3's literal class names stay |
| C21 | accept | The opener was the stub | ch21_opener.tex: Why it matters (69 words: CO<sub>2</sub> and SO<sub>2</sub> with `\val{s211-mu-so2}`, methane's nine vibrations and two infrared wavenumbers through `\val`, "before any energy is calculated", the orbital labels of 20.1); Before you start (52 words, eleven prerequisites by `\ref`) |
| C22 | accept | The matrix item reaches 21.1's challenge result without saying so | ch21_02_practice.tex (c): "Compare with your answer to \ref{chl-ch21-pgr-c3v}."; solution adds that, with H<sub>a</sub> on the *x* axis, *σ*<sub>v</sub>*C*<sub>3</sub> is 21.1's *σ*<sub>v</sub>′ and *C*<sub>3</sub>*σ*<sub>v</sub> its *σ*<sub>v</sub>″ |
| C23 | not applied here | Chapter 22 (22.1); its editor has it | none |
| C24 | not applied here | Chapter 22 (22.5 practice); its editor has it | none |

## Notation (batch `notation_proposals_ch21.md`)

The batch goes to the editor-in-chief unchanged. Inside Chapter 21, one meaning per symbol per section:

- *n*<sub>*i*</sub> and "species *i*" are gone from 21.3 (C2); *n*(Γ<sub>*i*</sub>) only, as 21.2 and the batch.
- Class names literal everywhere (C20).
- CH<sub>2</sub>Cl<sub>2</sub> in one orientation (C6), so the C<sub>2v</sub> axis convention of the batch holds for every item.
- 21.2 used italic *i* both as the index of Γ<sub>*i*</sub>, *χ*<sub>*i*</sub> and as the inversion ("under $i$"): the inversion is now said in words there; the batch's *χ*<sub>*i*</sub>, Γ<sub>*i*</sub> stay.
- 21.3 used plain *σ* both for the mirror plane and for 19.3's σ orbital label ("their $\sigma$ and $\pi$ orbitals"): now "their orbitals of different symmetry about the bond axis", so *σ* is only a mirror plane in 21.3. Whether orbital labels become upright book-wide stays the editor-in-chief's question (batch, collisions table).

## Deferred to the editor-in-chief

1. The notation batch as a whole (italic operations and upright species; *h*; *χ*; Γ; **D**(*R*) and the book's matrix style).
2. *R* for a general operation and *R*<sub>*x*</sub>, *R*<sub>*y*</sub>, *R*<sub>*z*</sub> for rotations meet in 21.2 and 21.3 (sums and table columns). Both are standard; left as they are, to be recorded in `spec/notation.md` §8 or changed by decision.
3. C16's Chapter 23 half (cite 21.3 for the g/u rule in 23.1) needs an edit outside Chapter 21.
