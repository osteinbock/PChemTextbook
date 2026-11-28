# ChatGPT review of the Chinese research files (first part, 2026-11-26)

Pasted by OS in the parent session on 2026-11-26, about 10:15 ET, as "first feedback from chatgpt". It covers
`termwork/research_norms.md` and `termwork/research_terms.md` only; ChatGPT's comparison with the rule package (the ZIP)
follows separately. Verbatim below. It is a suggestion list, not a decision: each point is checked before anything changes.

---

I've read both research files in full and checked the main authorities and several high-risk terms online. **The foundation is sound, but I would tighten several points before freezing the rules.** This is the research-file review; the ZIP comparison is still pending.

I would keep the proposed mainland Simplified Chinese, decimal point, Chinese punctuation and quotation marks, Song/Hei font pairing, upright Han characters, and descriptive wording for "activation energy at a particular temperature."

1. **Correct the standards' status and citations.**

   research_norms.md:50 describes the GB 3100–3102 series as mandatory, and research_terms.md:13 relies on the original GB designation. The official registry identifies **GB/T 3101-1993 and GB/T 3102.8-1993 as current recommended standards**; the latter was converted to recommended status following its 2016 review. Their original PDF covers do not establish their present status. Update the citations and the resulting authority hierarchy. [Official registry](https://std.samr.gov.cn/gb/search/gbDetailed?id=71F772D799E3D3A7E05397BE0A0AB82A)

2. **Add the missing mixed Chinese–English publishing standard.**

   **CY/T 154—2017** directly addresses this book's difficult cases: Chinese surrounding English, punctuation inside English quotations, English titles, spacing, font matching, and word breaks. It supports the proposed Song-plus-serif pairing and consistent spacing choices. It also supplies important exceptions to broad rules such as "use full-width punctuation": embedded English retains its internal conventions, and English book titles use italics. [Official standard](https://www.nppa.gov.cn/xxgk/fdzdgknr/hybz/202210/P020221004608768453140.pdf)

3. **Make scientific distinctions binding glossary rules.**

   The glossary should explicitly protect these distinctions:

   | Concept | Recommended treatment |
   |---|---|
   | Arrhenius activation energy | **活化能**, preserving \(E_a(T)=RT^2\,d\ln k/dT\); it can be temperature dependent or negative |
   | Barrier height / threshold energy | Keep the appropriate **能垒／势垒高度／阈能** distinction; avoid defining every activation energy as a positive barrier |
   | "Slow step" | Preserve the descriptive meaning; use **速率控制步骤** when the source establishes rate control |
   | Reaction extent \(\xi\) | **反应进度** |
   | Progress along an energy diagram | **反应进程** or the explicitly defined reaction coordinate |
   | Measured / fitted / evaluated / recommended | Keep these provenance descriptions distinct |

   The research already handles reaction extent versus diagram progress well. Carry that precision into the final rules. The agricultural definition cited for 活化能 should not govern this pilot's explanation of apparent activation energies. [IUPAC activation energy](https://goldbook.iupac.org/terms/view/A00102), [IUPAC rate control](https://goldbook.iupac.org/terms/view/R05139/plain)

4. **Close the digit-grouping configuration gap.**

   The cited settings `group-separator={\,}, group-minimum-digits=5` do **not by themselves** implement "decimals ungrouped." The documented default groups both integer and fractional parts.

   If Z3 adopts integer-only grouping, explicitly require **`group-digits=integer`**, or document the inherited setting. Test `8.314462618` and `12345.67890`; the reported `0.0080` example is too short to expose the difference. [siunitx manual, §4.5](https://mirrors.ibiblio.org/CTAN/macros/latex/contrib/siunitx/siunitx.pdf)

5. **Keep unit conversion under explicit editorial control.**

   The discussion of bar and atm should not automatically trigger replacement throughout the translation. My preference is to preserve the English quantities and notation, explaining **\(1\ \mathrm{bar}=100\ \mathrm{kPa}\)** at first use. Any adopted conversion must update the displayed value and unit together through the value system.

   The current BIPM brochure documents bar and its SI equivalent. Choosing Chinese terminology, choosing display units, and changing numerical expressions need separate decisions. [BIPM SI Brochure](https://www.bipm.org/en/publications/si-brochure)

6. **Strengthen the actual Chinese math-speech test.**

   The inference that falling back to `zh` is harmless is too reassuring. NVDA 2026.1's documented MathCAT choices include **Traditional Chinese (`zh-TW`)**; unsupported speech languages can fall back to English. This does not demonstrate failure of the pilot, but it makes testing necessary. [NVDA documentation](https://download.nvaccess.org/releases/2026.1/documentation/userGuide.html)

   Record the actual NVDA/MathCAT version, Mandarin voice, language settings, browser/PDF reader, and results for a fraction, negative exponent, chemical formula, and compound unit. A validator pass and a `zh/cn` directory are insufficient evidence.

7. **Make evidence strength more consistent.**

   The research candidly identifies duplicated teaching material and unrelated CNTERM hits. Preserve those caveats in the term base. Some "high" labels exceed the evidence criteria stated in research_terms.md:49.

   Record separately: confidence in the translation, authority actually verified, relevant scientific field, and independent usage evidence. For normative choices, retain a retrievable entry URL or identifier and dictionary edition. A familiar correct term can have weak documentary evidence.

8. **Add explicit typography and transformation acceptance criteria.**

   The font-family proposals are sensible. The final rules also need Chinese body size, leading, caption legibility, and mixed-font visual matching checked at actual reading size. The English layout settings should be evaluated in the Chinese pilot.

   Protect code, URLs, DOIs, software versions such as `1.11`, mathematical punctuation, and reference identifiers from general punctuation or spacing transformations. Keep short references and numerical quantities together across lines. [W3C Chinese layout requirements](https://www.w3.org/International/clreq/)

For the native reviewer, I would prioritize the Arrhenius section title, established names of individual physical constants, the broad box label "In practice," and readability of the actual typography. These are more useful questions than treating every ordinary phrase without an attested source as unresolved terminology.

No files were changed. I'll check these findings against the packaged rules when the ZIP arrives.
