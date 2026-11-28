# Version 2: decisions for the editor-in-chief

52 decisions in eight groups (publication 7, Lagrange multipliers 1, figures 12, house style 9, notation 2, science
16, process 1, other 4); taking every recommendation adds about +7.2 pages (+3.2 without the conceptual questions of
D47), and with the +2.0 pages of the agreed change items the book grows about 9 pages, just under your ten-page line.

The decisions cover the 46 review items with verdict "discuss" (`triage/summary.md`), six NEW items the triage agents
raised, and the scope of OS [131]. Detail and line numbers are in the linked triage files. Answer "D12: 2" or
"all as recommended except …". Page costs are print pages.

## Publication details and citation

### D1. Suggested citation
OS [002] · [triage/discuss_fm.md](triage/discuss_fm.md)
**Q:** Who is the author in the printed citation?
1. **(recommended)** You alone, with "written with Claude Opus 5.5 (Anthropic)" inside the citation: the credit stays visible. 0 pages.
2. Two citations, with and without Claude: faithful to the title page, but splits the citation count. 0 pages.
3. You alone, Claude not named: simplest, but hides how the book was written. 0 pages.
Files: copyright page, Zenodo record, new `CITATION.cff`. Title page, About the authors and preface signature unchanged.

### D2. Version number and date
OS [003]a, PC-001 · [triage/discuss_fm.md](triage/discuss_fm.md)
**Q:** Is this "Version 2.0, November 2026" (or the release month), set once in a macro?
1. **(recommended)** Version 2.0, plus one preface sentence that v2 corrects and extends v1 and that the reply letter lists every change: it is the edition to advertise. 0 pages.
2. Version 1.1: undersells the edition you plan to advertise. 0 pages.
Files: title page, copyright page, preface, one macro; tag `v2.0` and GitHub Release.

### D3. DOI
OS [003]b · [triage/discuss_fm.md](triage/discuss_fm.md)
**Q:** How does the PDF get a DOI it can print?
1. **(recommended)** You reserve a version DOI on a hand-made Zenodo record, we print it with the concept DOI ("this version", "all versions"), then you upload and publish. 0 pages; about 15 minutes of your time.
2. Concept DOI only: never changes, but does not identify v2.0. 0 pages.
3. No DOI: the citation then rests on a URL. 0 pages.
Files: copyright page (three places), citation.

### D4. Web address of the HTML edition and repository visibility
OS [003]c–d · [triage/discuss_fm.md](triage/discuss_fm.md)
**Q:** Print `https://osteinbock.github.io/PChemTextbook/` (or your domain, if ready) and make the repository public at release?
1. **(recommended)** Yes to both, after a check that no file holds secrets or sealed planted errors: the printed repository and issue links work, and Pages from a private repository needs a paid plan. GitHub redirects a later custom domain. 0 pages.
2. Keep the repository private and remove its links: breaks the book's promise of open sources. 0 pages.
Files: copyright page, Changing this book. Buying a domain and flipping visibility are your own actions.

### D5. Licenses
OS [003]e · [triage/discuss_fm.md](triage/discuss_fm.md)
**Q:** Keep CC BY 4.0 for text, figures and data and MIT for code, and add the license files?
1. **(recommended)** Yes: add `LICENSE` (MIT), `LICENSE-content.md` (CC BY 4.0) and the GUST Font License notice beside the TeX Gyre fonts (plus SIL OFL for Inter if its files are in the repository); link the file from the book. Standard split. 0 pages.
2. CC BY 4.0 for everything, code included: simpler, but Creative Commons advises against it for software. 0 pages.
Files: repository root, `book/fonts/`, copyright page.

### D6. AI-use statement for version 2
NEW-fm-1 · [triage/discuss_fm.md](triage/discuss_fm.md)
**Q:** Should the copyright page and preface say that v2 answers your full review and an outside AI review?
1. **(recommended)** One sentence in each, and "reviewed in part" changed to match what you did; you confirm the reviewing model's name and that you read the whole book. The copyright page is the formal AI-use statement, so it must stay accurate. 0 pages.
2. Preface only: leaves the formal statement describing v1. 0 pages.
Files: `frontmatter_copyright.tex`, `frontmatter_preface.tex`.

### D7. "The checkers caught most of them"
NEW-fm-2, `work/os_queue.md` item 12 (11-14) · [triage/discuss_fm.md](triage/discuss_fm.md)
**Q:** Replace the unmeasured preface claim with the measured counts from the v1 review?
1. **(recommended)** Yes: "an independent review of version 1 then found N errors and M smaller problems …, which version 2 corrects", with N and M the confirmed counts from the reply letter; keep the nitrogen dioxide example. 0 pages.
2. Delete the clause only: safe, but drops the book's best evidence. 0 pages.
3. Keep it: the unmeasured claim you flagged. 0 pages.
Files: `frontmatter_preface.tex:73`, filled after the v2 edits.

## Lagrange multipliers (Part V)

### D8. How Lagrange multipliers enter Section 25.1
OS [004] · [triage/discuss_ch25.md](triage/discuss_ch25.md)
**Q:** Which route? (Any route reverses outline decision 3 of 11-15.)
1. **(recommended)** Optional Derivation box after the Stirling form of ln W: method in its own steps, Boltzmann distribution, β = 1/k_BT confirmed against the reservoir route, which stays the main line for 26.1; C25.2 gains "repeat with multipliers". +0.7 page; 15–20 minutes of lecture if presented, none if skipped.
2. Multipliers as the main route, reservoir argument only to identify β: the conventional order, but not skippable and needs half a page in Chapter 0. About +0.9 page; 30–40 minutes.
3. A challenge only (C25.2 teaches the method): most students never see it. +0.2 page; 30–45 minutes of homework.
Files: `ch25_01.tex`, C25.2 and solution, `outline/` decision 3, `notation.md` §7 (α as the population multiplier, free in Part V).

## Figures, images and licenses

Modern photographs (D9, D12, D13, D14, D17) need the rule in D21. Every download needs your ok; every image gets a
license check on its file page, a watermark check, an `images.json` entry, alt text and a long description.

### D9. NIST strontium clock and UHV STM photographs
OS [010] · [triage/discuss_ch00.md](triage/discuss_ch00.md)
**Q:** Add either photo?
1. **(recommended)** The clock only, in Section 0.1 beside the cesium second, and only if its NIST page states public domain (its JILA credit may not be a US-government work). +0.3 page.
2. Both: the STM adds little, since Fig. 15.5 already shows STM output. About +0.6 page.
3. Neither: Chapter 0 stays at 15 pages. 0 pages.
Files: `ch00_01.tex`, `images.json`, registry source for the caption claim on optical clocks.

### D10. Replacement for Carnot's plate (Fig. 4.6)
OS [005] · [triage/discuss_ch04.md](triage/discuss_ch04.md)
**Q:** Carnot's opening page or a piston-to-crank schematic?
1. **(recommended)** The opening page of the *Réflexions* (1824, public domain in the US and France), with one sentence on piston and crank in the text; the caption explains "météores" (weather, not an error). 0 pages.
2. A TikZ piston, rod and crank: answers the students' question, but a new schematic for your review and no history image. 0 pages.
3. Delete Fig. 4.6. −0.3 page.
Files: `ch04_03.tex`, `images.json`, figure files.

### D11. Year of the Leiden photograph (Fig. 1.9)
PC-832 · [triage/discuss_ch01.md](triage/discuss_ch01.md)
**Q:** The caption says 1908, Leiden's catalog says 1911; what should it print?
1. **(recommended)** No year in the caption; 1908 stays for the first liquefaction in the prose; both dates and sources go to the registry. The release blocker on its US status (os_queue item 1) is unchanged. 0 pages.
2. "1911", after an agent confirms the catalog entry. 0 pages.
3. Keep 1908, against Leiden's own catalog. 0 pages.
Files: Fig. 1.9 caption, registry, `images.json`.

### D12. Fuel-cell MEA micrograph (CC BY-SA 4.0)
OS [011] · [triage/discuss_ch05.md](triage/discuss_ch05.md)
**Q:** Use the micrograph, and where?
1. **(recommended)** In Section 9.3's "Fuel cells", unmodified, credited with the author's false-color note: that subsection names the membrane and electrodes the image shows. +0.3 page.
2. In 5.1 beside the In practice box: the box's thermodynamic point does not need the layers. +0.3 page.
3. Not at all. 0 pages.
Files: `ch09_03.tex`, `images.json`. BY-SA binds only the image, but forks that crop it must stay BY-SA.

### D13. Red blood cells in solutions of different tonicity (CC BY-SA 3.0)
OS [161] · [triage/discuss_ch07.md](triage/discuss_ch07.md)
**Q:** Add the Commons micrographs to Section 7.3?
1. **(recommended)** Yes, unmodified, if it reads well at one-column width: it shows exactly what the paragraph describes. +0.3 page.
2. No: the paragraph stands alone, and BY-SA adds a reuse condition for forks. 0 pages.
Files: `ch07_03.tex` (near lines 378–384), `images.json`.

### D14. Intergranular corrosion micrographs (Liu et al. 2019)
OS [014] · [triage/discuss_ch09.md](triage/discuss_ch09.md)
**Q:** Add them to the corrosion subsection of 9.3?
1. **(recommended)** Yes, after the license is read on the article page: two panels (10 and 120 min), brightened uniformly with the change stated, plus two sentences on chromium-depleted grain boundaries. +0.3 page.
2. All four panels: small panels may be hard to read in print. +0.4 page.
3. No. 0 pages.
Files: `ch09_03.tex`, `images.json`, registry source for the metallurgy statement.

### D15. 1927 Solvay photograph
OS [007] · [triage/discuss_ch13.md](triage/discuss_ch13.md)
**Q:** Add it now?
1. **(recommended)** No: protected in Belgium until January 1, 2033, and every Commons copy is under a deletion request; keep the conference in words in 14.2. 0 pages.
2. Add it as US-only public domain: breaks rule 8 for readers and forks in Europe. About +0.3 page.
Files: none.

### D16. Redraw of Fig. 13.11 (diffraction paths)
OS [018] · [triage/discuss_ch13.md](triage/discuss_ch13.md)
**Q:** Which geometry should the redrawn figure show?
1. **(recommended)** The head-on surface grating Davisson used, with two incoming and two outgoing rays and the extra path Δs = d sin θ drawn thick; the caption keeps the contrast with Bragg's 2d sin θ. Only the figure, alt text and long description change. 0 pages.
2. Bragg planes (2d sin θ): familiar from X-ray work, but the example, Eq. 13.24, C13.11 and the two-slit transfer must be rewritten. 0 pages, large effort.
3. Both, in two panels: two messages in one figure. +0.3 page.
Files: figure source, `ch13_04.tex` caption and descriptions.

### D17. CdSe quantum-dot photograph (Section 15.2)
OS [093] · [triage/discuss_ch15.md](triage/discuss_ch15.md)
**Q:** Add a photo of graded-size quantum-dot suspensions?
1. **(recommended)** The US Department of Energy / Los Alamos image, if its file page confirms public domain and the color series is clean: least restrictive license. +0.3 page.
2. The Rice University vials (CC BY-SA 3.0): size labels teach more, but BY-SA complicates forks. +0.3 page.
3. No photo: the text and the Quick example carry the point. 0 pages.
Files: `ch15_02.tex`, `images.json`, `ch15_02.py` (descriptions).

### D18. Credit lines for modified CC BY images
PC-831 · [triage/discuss_ch15.md](triage/discuss_ch15.md)
**Q:** Should the credits state modifications and link the license, as CC BY 4.0 §3(a) asks?
1. **(recommended)** Yes, in the generator: `make_credits.py` prints the `modification` and `license_url` fields already in `images.json`; today only Fig. 15.5 is affected, and later images are covered. 0 pages.
2. Hand-edit the one credit line. 0 pages.
Files: `compute/make_credits.py`.

### D19. Bunsen–Kirchhoff spectroscope engraving
OS [008] · [triage/discuss_ch21.md](triage/discuss_ch21.md)
**Q:** Add the engraving, and where?
1. **(recommended)** Section 17.3, at "a spectroscope resolves its light into two lines", with one sentence of history from the registry; no rule exception. +0.3 page.
2. Section 13.3, beside the story: the natural home, but you would waive "one historical image per section". +0.3 page.
3. Not at all: Fraunhofer's plate already carries spectroscopy history. 0 pages.
Files: `ch17_03.tex`, `images.json`.

### D20. β-carotene spectrum in Figs. 22.2 and 23.1
OS [126] · [triage/discuss_ch22.md](triage/discuss_ch22.md)
**Q:** Keep both figures of the same trace?
1. **(recommended)** Keep both, and make the repeat deliberate with one clause in Fig. 23.1 ("the band of Figure 22.2, now on the ε scale"): each does a different job. 0 pages.
2. Cut Fig. 22.2: 22.1 loses its only figure. −0.3 page.
3. Replace Fig. 22.2 with another absorber: new data for little gain. 0 pages.
Files: Fig. 23.1 caption and `ch23_01.tex`; the PC-350 provenance fix applies either way.

## House-style and rule-file changes

Rule files touched if every recommendation is taken: `figures_and_accessibility.md` §1 (D21); `formatting.md` §1
(D28), §5 (D22), §6 (D26, D27), §7 (D24, D25), §10 (D29); `style_guide.md` §7 (D23), §12 (D47); `notation.md` §3,
§6, §8 (D31), §7 (D8). Each change gets a row in `spec/CHANGELOG.md`.

### D21. Modern third-party scientific images
OS [014] (sets the precedent for D9, D12–D14, D17) · [triage/discuss_ch09.md](triage/discuss_ch09.md)
**Q:** Should `figures_and_accessibility.md` §1 allow modern third-party images (micrographs, spectra, photos of samples and instruments) under the §1a license rules?
1. **(recommended)** Yes, one table row: v1 already has one such image (Fig. 15.5, the quantum corral), so the rule records practice. 0 pages.
2. No: historical images only; D9, D12–D14 and D17 then fall, and Fig. 15.5 stays as your 11-14 exception. 0 pages.
Files: `spec/figures_and_accessibility.md` §1.

### D22. Separator in box titles
OS [016], OS [017] · [triage/discuss_book.md](triage/discuss_book.md)
**Q:** How should the label meet the title in the 201 titled boxes?
1. **(recommended)** A colon in all four types and both editions ("Example 10.2: …"), label joined to the title by a no-break space so it never ends a line alone: one rule, matches the HTML for two types already. 0 pages; two macros.
2. Colon only after In practice and A look back: two conventions. 0 pages.
3. No punctuation, label in garnet bold: differs from the HTML. 0 pages.
Files: `opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml`, `formatting.md` §5.

### D23. Comma after an introductory phrase
OS [103] · [triage/discuss_book.md](triage/discuss_book.md)
**Q:** Which rule goes into `style_guide.md` §7?
1. **(recommended)** A comma after an introductory phrase of four or more words and after any opener that ends in a symbol, number or equation: removes the ambiguous "For $l=0$ the …" cases (249 in v1) and matches US usage. 0 pages; done in the serial-comma pass.
2. Only the second half (openers ending in math or a number): fewer edits, the rest left to taste. 0 pages.
3. After every introductory phrase: reads stiffly after "At first". 0 pages.
Files: `style_guide.md` §7; all chapters in pass 1.

### D24. Digits in prose, 298.15 K, and guard digits in the scripts
OS [147], PC-031 · [triage/discuss_book.md](triage/discuss_book.md)
**Q:** Adopt one three-sentence precision rule for `formatting.md` §7?
1. **(recommended)** (a) Scripts carry full precision and round once, at display; (b) prose gives two or three figures, full precision stays in tables, Data cards, Method lines and solutions; (c) 298.15 K only where the standard temperature matters, else "room temperature (298 K)" or "25 °C". Fixes the about 155 PC-031 sites (last digit only, each listed in the reply letter) and the 98 six-figure numbers you found hard to read. About 0 pages; chapter editors with their scripts.
2. Guard digits only: long numbers in prose stay. 0 pages.
3. Prose precision only: printed results still disagree with their own inputs. 0 pages.
Files: `formatting.md` §7; compute scripts and prose in 25 chapters.

### D25. Four-digit numbers
PC-043, `work/os_queue.md` item 4 · [triage/discuss_ch03.md](triage/discuss_ch03.md)
**Q:** 1000 or 1,000 in prose?
1. **(recommended)** Ungrouped 1000–9999, comma from 10,000: matches the equations and tables (siunitx), the interim rule most chapters followed, and the GPT review. 0 pages; about 29 edits.
2. Comma from 1,000: then disagrees with every equation and table unless siunitx changes too. 0 pages.
Files: `formatting.md` §7; about 29 sites.

### D26. Grouped denominators in inline fractions
PC-377, PC-707, `work/os_queue.md` item 13, book-wide pass 11 (column K in `triage/book.md`; PC-366 is one cited site) · [triage/discuss_ch24.md](triage/discuss_ch24.md)
**Q:** Should `formatting.md` §6 require grouping a denominator of more than one symbol, 1/(πT₂), E_a/(RT), applied book-wide?
1. **(recommended)** Yes, everywhere in the source, by a scripted pass that a checker reviews: fixes print ambiguity and the HTML MathML (which reads every one as (a/b)·c) together; ISO 80000-2. 0 pages; about 570 sites, one agent pass plus a checker.
2. Only the sites the reviews list: every other instance stays wrong in the HTML. 0 pages.
3. Rewrite in HTML post-processing: cannot tell products from quotients. 0 pages.
Files: `formatting.md` §6; all chapters and solutions.

### D27. Step labels in mechanism displays
OS [063] · [triage/discuss_ch10.md](triage/discuss_ch10.md)
**Q:** Move the labels "(1, −1)" behind the reactions?
1. **(recommended)** Yes, as a second aligned column with the plain numbers ("A + M ⇌ A* + M   (1, −1)"): where readers expect a tag, and it matches "step 1" in the prose. 0 pages; check 320 px reflow of the HBr display.
2. Behind, as (R1), (R−1): matches 11.3's table, but every "step n" in 10.5 must be reworded. 0 pages, larger edit.
3. Keep v1. 0 pages.
Files: `ch10_05.tex`, `ch23_03.tex`, `formatting.md` §6.

### D28. Character tables in the back matter
NEW-bm-6 · [triage/discuss_bm.md](triage/discuss_bm.md)
**Q:** The spec promises back-matter character tables that v1 does not have; drop the promise or add them?
1. **(recommended)** Drop it from `formatting.md` §1; C2v and C3v stay in Section 21.2 where they are used. 0 pages.
2. Add one page for the groups Part IV uses, generated from new registry entries. +1 page.
Files: `formatting.md` §1, or `make_data.py` and the registry.

### D29. Answers-only print edition
NEW-bm-7, PC-225 · [triage/discuss_bm.md](triage/discuss_bm.md)
**Q:** Build the answers-only print back matter (your 11-15 decision) in v2, or defer it?
1. **(recommended)** Defer: full solutions stay in print, the HTML gains the PC-225 forward links, and `formatting.md` §10 records the deferral. No risk to the 922 problem–solution pairs. 0 pages.
2. Build it now: `\answer` marks in all 922 solutions, a companion-PDF build, HTML disclosures. −55 to −65 pages; large effort that no review asked for.
3. HTML disclosures only (needs the marks of option 2). 0 pages, medium effort.
Files: `formatting.md` §10 and the CLAUDE.md header; option 2 also preface and copyright page.

## Notation

### D30. ν and v look alike
OS [069] · [triage/discuss_book.md](triage/discuss_book.md)
**Q:** Fix the look-alike glyph by font or by symbol?
1. **(recommended)** Take only the ν glyph from a second math font with a clearly Greek ν (unicode-math `range=`, same font in the HTML CSS); you see Eq. 13.1 and one spectroscopy page in two or three candidates first; the six matplotlib figures get the tested fallback. No symbol or chapter edits. 0 pages.
2. Change symbols where the two meet (e.g. wave speed as c): needs a `notation.md` change and leaves the glyph elsewhere. 0 pages.
3. Keep as is. 0 pages.
Files: `opchem-print.sty`, `opchem.css`, six figure scripts.

### D31. Record three existing usages in `notation.md`
PC-070, PC-072, NEW-ch21-1 · [triage/discuss_ch10.md](triage/discuss_ch10.md), [triage/discuss_ch17.md](triage/discuss_ch17.md), [triage/discuss_ch21.md](triage/discuss_ch21.md)
**Q:** Amend the rule file to match the book, rather than the book to match the rule file?
1. **(recommended)** Yes, all three: §3 "[B] may be a number concentration in molecule cm⁻³ in gas kinetics, unit always stated"; §6 and §8 "g_e from Section 17.3, g in Part IV, degeneracy g only in Part V"; a "Molecular symmetry (Chapter 21)" group in §6 and "h: order of a group in Chapter 21 only" in §8. No text changes, so no new errors. 0 pages.
2. Rewrite the text instead: N_B/V in Chapters 10 and 27; drop g_e from Part III. Many edits across chapters and solutions. 0 pages.
Files: `spec/notation.md` §3, §6, §8.

## Science and content choices

### D32. Section 0.3 "Estimates and approximations"
OS [155], OS [027], PC-217 · [triage/discuss_ch00.md](triage/discuss_ch00.md)
**Q:** Rework the middle of 0.3 as you suggested?
1. **(recommended)** Keep both ends; replace the Fermi paragraph with "Tools for estimates": bounding and the geometric mean (Fermi in one sentence), the dominant term, scaling laws, each with one physical case; P0.15 becomes the breath-volume estimate that prepares C0.6. +0.7 page (Chapter 0 about 15.7).
2. Fermi paragraph into the A look back box, plus one paragraph on the dominant term. +0.2 page.
3. Leave 0.3 as is (with OS [026], OS [097] only); P0.15 stays. 0 pages.
Files: `ch00_03.tex`, its practice and solutions, `ch00_03.py`.

### D33. "Away from condensation" in the Key idea of 1.1
OS [029] · [triage/discuss_ch01.md](triage/discuss_ch01.md)
**Q:** Add the qualifier?
1. **(recommended)** No change: pV = nRT is the p → 0 limit at every temperature, and the body already calls it a limiting law. 0 pages.
2. One clause in the body: "and more slowly the closer it is to condensing". 0 pages.
3. Add it to the Key idea: correct but redundant. 0 pages.
Files: `ch01_01.tex` (option 2 or 3).

### D34. "Measured" for reference-equation and evaluated values
PC-005 (pass 17 in `triage/book.md`) · [triage/discuss_ch01.md](triage/discuss_ch01.md)
**Q:** Which labeling convention?
1. **(recommended)** One sentence in the data-source statements ("values called measured include evaluated reference data …"), plus local fixes only where a comparison is circular or misleads, such as P1.16(b) and C1.6(c). About 10 edits. 0 pages.
2. Relabel every instance: about 40 edits in captions, alt text and solutions, clumsy prose. 0 pages.
3. Leave it: circular comparisons keep teaching that a model was tested against experiment. 0 pages.
Files: front matter, data-collection introduction, about 10 sites.

### D35. Critical opalescence
OS [158] · [triage/discuss_ch02.md](triage/discuss_ch02.md)
**Q:** Add two sentences, and where?
1. **(recommended)** Section 1.4, right after the critical conditions: the flat isotherm explains the density fluctuations and the milky look; names no one. +0.1 page.
2. Section 6.1: fits the phase diagram but points back five chapters for the reason. +0.1 page.
3. Leave it out. 0 pages.
Files: `ch01_04.tex`.

### D36. Silver chloride "solubility" in chloride solutions
PC-105 · [triage/discuss_ch08.md](triage/discuss_ch08.md)
**Q:** The printed values are free Ag⁺; how should 8.3 handle the chloride complexes?
1. **(recommended)** Relabel as free silver-ion molality and add one sentence that most dissolved silver is in chloride complexes (registry β values): keeps the common-ion lesson. +0.05 page.
2. Compute and plot total dissolved silver beside the free ion. +0.2 page; new calculation.
Files: `ch08_03.tex`, Fig. 8.4 and descriptions, Your turn, P8.17.

### D37. In practice "A clock in a vial" (11.3)
OS [066] · [triage/discuss_ch11.md](triage/discuss_ch11.md)
**Q:** With the recipe in the new photo's caption (OS [064]), delete the box?
1. **(recommended)** Delete it; its safety sentence moves to the caption or the BZ paragraph. −0.2 page.
2. Keep the box with the recipe; the caption points to it. 0 pages.
Files: `ch11_03.tex`.

### D38. Trehalase k_cat
PC-801 · [triage/discuss_ch11.md](triage/discuss_ch11.md)
**Q:** Switch to the primary value (860 s⁻¹, Mori et al. 2009) if the registry agent confirms it?
1. **(recommended)** Yes: recompute the Your turn and P11.12 with the assay conditions, note the compilation value in the registry. An intentional change of two answers. 0 pages.
2. Keep Wolfenden and Yuan's 2.6 × 10³ s⁻¹ and note the conflict in the registry only. 0 pages.
Files: registry, `ch11_02` example, P11.12, `ch11_02.py`.

### D39. Gaussian details in 14.2
OS [088] · [triage/discuss_ch14.md](triage/discuss_ch14.md)
**Q:** How to lighten them (Eq. 14.9 and Example 14.2 must stay)?
1. **(recommended)** Trim in place: one line for the exponent chain, drop the numbers that Example 14.2 computes again. −0.1 page.
2. Move the normalization into a skippable Derivation box. 0 pages.
3. Leave it. 0 pages.
Files: `ch14_02.tex`.

### D40. Taylor expansion of the bond potential (15.3)
OS [094] · [triage/discuss_ch15.md](triage/discuss_ch15.md)
**Q:** Keep it?
1. **(recommended)** Keep it, led by one plain sentence ("near its lowest point every smooth curve looks like a parabola"): it is where k_f = V″(r_e) comes from, and 22.3 expands again. 0 pages.
2. Replace by words: −0.1 page, but 22.3 then meets the expansion cold.
3. Leave it as is. 0 pages.
Files: `ch15_03.tex`.

### D41. Section 17.1 and the spherical Laplacian
OS [102] · [triage/discuss_ch17.md](triage/discuss_ch17.md)
**Q:** Derive ∇² in spherical coordinates, and where should 17.1 lose length?
1. **(recommended)** Keep ∇² stated; add a (Math skill) challenge for the radial part only; merge the three comparisons with experiment into one. Net −0.3 page.
2. Full Derivation box: long chain-rule algebra the chapter does not use. +0.7 page.
3. Leave it (PC-609 fix only). 0 pages.
Files: `ch17_01.tex`, its practice and solutions.

### D42. One-electron term symbols in 17.3
OS [108] · [triage/discuss_ch17.md](triage/discuss_ch17.md)
**Q:** Keep them in 17.3 or start term symbols in 18.4?
1. **(recommended)** Keep: 17.3 needs a label for each j level, and 18.4 builds on it. 0 pages.
2. Plain labels in 17.3: touches text, Table 17.4, Fig. 17.8, four practice items and 18.4. −0.1 page.
Files: none (option 2: `ch17_03`, `ch18_04`).

### D43. Section 18.1 as a gateway
OS [109] · [triage/discuss_ch18.md](triage/discuss_ch18.md)
**Q:** How can an instructor who skips 18.1 still reach shielding, penetration and Pauli?
1. **(recommended)** Keep your 11-13 order; two sentences at the start of 18.2 state the two results it uses, and the opener says 18.1 can be read later. +0.1 page.
2. Move 18.1 after 18.4: large rewrite of 18.2, its example, figure and practice. 0 pages net.
3. Leave it. 0 pages.
Files: `ch18_02.tex`, `ch18_opener.tex`.

### D44. Pronunciation of "Hund"
OS [112] · [triage/discuss_ch18.md](triage/discuss_ch18.md)
**Q:** Say once how to pronounce it?
1. **(recommended)** Yes, one parenthesis at the term in 18.4 (roughly "hoont"); students hear "hunds" in class. 0 pages; one registry entry if the first name is given.
2. No: the book gives no other pronunciations. 0 pages.
Files: `ch18_04.tex`.

### D45. Misconception box on infrared-inactive vibrations (21.3)
OS [122] · [triage/discuss_ch21.md](triage/discuss_ch21.md)
**Q:** Keep the box?
1. **(recommended)** Keep it and reword the opener so it claims no frequency ("It is easy to assume …"): its content prepares the vibrational heat capacity of Part V. 0 pages.
2. Cut it. −0.1 page.
Files: `ch21_03.tex`.

### D46. Transition-state theory through R ⇌ TS‡ → P
OS [006], PC-007 · [triage/discuss_ch27.md](triage/discuss_ch27.md)
**Q:** How should 27.1 derive k = κ(k_BT/h)K‡?
1. **(recommended)** Two elementary steps: quasi-equilibrium to the complex, then a first-order crossing from the free-flux argument (C27.1 moved into the text); fixes PC-007's "swinging vibration" at the root; the oscillator route becomes the challenge. +0.3 page; lecture time as now (about 15 minutes).
2. Keep the oscillator derivation, framed by the scheme, with PC-007's minimal wording fix. +0.1 page.
3. Both crossing arguments in the text: derives the same factor twice. +0.5 page; 5–10 more minutes.
Files: `ch27_01.tex`, Eq. 27.2, Fig. 27.1, misconception box, P27.4, C27.1. Every number stays.

### D47. Conceptual questions at the chapter ends
OS [151] · [triage/discuss_bm.md](triage/discuss_bm.md)
**Q:** Add questions answered in words?
1. **(recommended)** Two per chapter (56), first in each practice list, each with a written answer of at most about 60 words, checked like a misconception box; not called "Discussion questions" (rule 4). +4 pages with full solutions in print (about +2 with an answers-only edition, D29).
2. Three or four per chapter. +7 pages, most of the ten-page allowance.
3. None: misconception boxes and Your turn prompts carry the conceptual checks. 0 pages.
Files: practice and solution files of 28 chapters, `style_guide.md` §12, one preface sentence.

## Process

### D48. Originality check
OS [153] · [triage/discuss_book.md](triage/discuss_book.md)
**Q:** Which originality check should v2 run on the 922 prompts?
1. **(recommended)** A sampled check: 60 random prompts, web-searched for their distinctive setup; no hit is reported as measured, a hit is rewritten and its chapter screened in full. 0 pages; about one agent hour.
2. A full screen of all 922 (model memory, then web search for flagged ones). 0 pages; about three agent hours.
3. No check: the answer stays "probably clean, not measured". 0 pages.
Files: a check script and its log; book files only if a match is found.

## Other

### D49. Tagged-PDF math grouping of delimited bases
PC-212 (pass 11) · [triage/discuss_ch00.md](triage/discuss_ch00.md)
**Q:** Fix the about 1,750 cases where the PDF tags (a^x)^y with the superscript on the closing delimiter?
1. **(recommended)** A one-chapter trial in Chapter 0; if luamml groups correctly and veraPDF passes, script it book-wide; if not, the accessibility statement points to the HTML edition, which is correct. 0 pages; small trial.
2. Leave it: the tagged PDF keeps a known defect. 0 pages.
3. Script all 1,750 at once: risks the print layout. 0 pages.
Files: Chapter 0 sources first; then all chapters and solutions.

### D50. Method, Answer and Your turn as real headings
PC-864 · [triage/discuss_ch03.md](triage/discuss_ch03.md)
**Q:** Let screen-reader users jump between the parts of a worked example?
1. **(recommended)** HTML only: the `\step` binding emits h4 under the example's h3; print stays run-in so the PDF/UA-2 pass is not put at risk. 0 pages; one macro, axe check at 320 px.
2. Both editions, with a whole-book veraPDF rerun. 0 pages.
3. No change: WCAG does not require headings here. 0 pages.
Files: `opchemhtml.sty.ltxml` (option 2 also `opchem-print.sty`).

### D51. Workflow notes in the printed data sources
NEW-ch12-2 · [triage/discuss_ch12.md](triage/discuss_ch12.md)
**Q:** Drop notes like "not opened: the publisher refused automated access" from the printed sources?
1. **(recommended)** Yes; they stay in `registry/data.json`: readers need the citation, the check record belongs to the process record and the paper. 0 pages.
2. Keep them in print: transparent, but reads like an internal log. 0 pages.
Files: `make_data.py` (generated `data.tex`).

### D52. How far to thin back-references
OS [131] scope (the Chapter 24 item itself is "change") · [triage/discuss_ch24.md](triage/discuss_ch24.md)
**Q:** Apply the Chapter 24 thinning (keep a pointer only where a step needs it) to the rest of Part IV?
1. **(recommended)** Chapters 21–24: 22.2, 22.3 and 23.1 are as dense as 24.1. Small saving, not estimated (counted 0).
2. Chapter 24 and 23.3 only, as you asked. Already in the change items.
3. The whole book: the largest pass, where earlier chapters need it least. Small saving.
Files: Part IV section files.

## Summary

| Decision | IDs | Recommendation | Pages |
| --- | --- | --- | --- |
| D1 Citation | OS [002] | You alone, "written with Claude Opus 5.5" in the citation | 0 |
| D2 Version and date | OS [003]a, PC-001 | Version 2.0, one macro, one preface sentence | 0 |
| D3 DOI | OS [003]b | Reserve a Zenodo version DOI; print it and the concept DOI | 0 |
| D4 Web address, repository | OS [003]c–d | github.io (or domain); repository public at release | 0 |
| D5 Licenses | OS [003]e | CC BY 4.0 content, MIT code, license files and font notices | 0 |
| D6 AI-use statement | NEW-fm-1 | One sentence each on copyright page and preface | 0 |
| D7 Checkers sentence | NEW-fm-2, os_queue 12 | Measured counts from the reply letter | 0 |
| D8 Lagrange multipliers | OS [004] | Optional Derivation box in 25.1; C25.2 part | +0.7 |
| D9 Strontium clock | OS [010] | Clock in 0.1 if public domain; no STM | +0.3 |
| D10 Carnot plate | OS [005] | Opening page of the *Réflexions* | 0 |
| D11 Leiden photo year | PC-832 | No year in the caption | 0 |
| D12 MEA micrograph | OS [011] | Section 9.3, unmodified (BY-SA) | +0.3 |
| D13 Red blood cells | OS [161] | Add to 7.3, unmodified (BY-SA) | +0.3 |
| D14 Corrosion micrographs | OS [014] | Two panels after license check | +0.3 |
| D15 Solvay photo | OS [007] | No photo until 2033 | 0 |
| D16 Fig. 13.11 redraw | OS [018] | Head-on grating, Δs = d sin θ | 0 |
| D17 CdSe photo | OS [093] | DOE/Los Alamos image if public domain | +0.3 |
| D18 Credit lines | PC-831 | Generator prints modification and license link | 0 |
| D19 Spectroscope engraving | OS [008] | Section 17.3 | +0.3 |
| D20 Carotene twice | OS [126] | Keep both, back-reference in Fig. 23.1 | 0 |
| D21 Modern images rule | OS [014] | Allow under §1a (`figures_and_accessibility.md` §1) | 0 |
| D22 Box-title colon | OS [016], OS [017] | Colon in all boxes, no-break space | 0 |
| D23 Introductory comma | OS [103] | Four-word or math-ending openers (`style_guide.md` §7) | 0 |
| D24 Precision rule | OS [147], PC-031 | Round once; 2–3 figures in prose; 298.15 K only when meant | 0 |
| D25 Four-digit numbers | PC-043, os_queue 4 | 1000 ungrouped, 10,000 with comma | 0 |
| D26 Slash denominators | PC-377, PC-707, os_queue 13, pass 11 | Group book-wide by script plus checker | 0 |
| D27 Mechanism labels | OS [063] | After the reaction, plain numbers | 0 |
| D28 Character tables | NEW-bm-6 | Drop the promise from `formatting.md` §1 | 0 |
| D29 Answers-only edition | NEW-bm-7, PC-225 | Defer; forward links in HTML | 0 |
| D30 ν and v | OS [069] | ν glyph from a second math font, samples first | 0 |
| D31 notation.md entries | PC-070, PC-072, NEW-ch21-1 | Amend the rule file, no text changes | 0 |
| D32 Section 0.3 | OS [155], OS [027], PC-217 | "Tools for estimates"; new P0.15 | +0.7 |
| D33 Key idea 1.1 | OS [029] | No change | 0 |
| D34 "Measured" | PC-005 | One sentence plus about 10 local fixes | 0 |
| D35 Critical opalescence | OS [158] | Two sentences in 1.4 | +0.1 |
| D36 AgCl in chloride | PC-105 | Free Ag⁺ label plus one sentence | +0.05 |
| D37 BZ In practice box | OS [066] | Delete; keep the safety note | −0.2 |
| D38 Trehalase k_cat | PC-801 | Primary value if confirmed | 0 |
| D39 Gaussian in 14.2 | OS [088] | Trim in place | −0.1 |
| D40 Taylor expansion | OS [094] | Keep, with a plain lead sentence | 0 |
| D41 17.1 Laplacian | OS [102] | Radial-part challenge; merge comparisons | −0.3 |
| D42 Term symbols 17.3 | OS [108] | Keep | 0 |
| D43 18.1 gateway | OS [109] | Keep order; two bridging sentences | +0.1 |
| D44 Hund | OS [112] | One parenthesis | 0 |
| D45 IR-inactive box | OS [122] | Keep, reworded opener | 0 |
| D46 Transition-state theory | OS [006], PC-007 | Two steps with the flux argument | +0.3 |
| D47 Conceptual questions | OS [151] | Two per chapter, written answers | +4.0 |
| D48 Originality check | OS [153] | Sample of 60 prompts, about one agent hour | 0 |
| D49 PDF math grouping | PC-212 | One-chapter trial first | 0 |
| D50 Example headings | PC-864 | h4 in HTML only | 0 |
| D51 Printed source notes | NEW-ch12-2 | Drop from print, keep in registry | 0 |
| D52 Back-reference thinning | OS [131] | Chapters 21–24 | 0 |
| **All recommendations** | | | **+7.2** |
