# Discuss items, Chapter 1

### OS [029] — Section 1.1, Key idea

You marked "away from condensation" as tentative. Should the Key idea "At low pressure every gas obeys pV = nRT,
whatever its molecules are; …" carry that qualifier?

1. **Recommended: no change.** The ideal gas law is the limit p → 0 at every temperature, and a gas at low enough
   pressure is far from condensation automatically (saturated water vapor at 298 K, about 0.03 bar, departs from Z = 1 by only a fraction of a percent; not
   recomputed here). The
   body already calls it "a limiting law, which every gas approaches more closely the lower its pressure"
   (ch01_01.tex:79–80).
2. Add the caveat in the body, not the Key idea: one clause at ch01_01.tex:80, "and more slowly the closer it is to
   condensing", which makes your point (deviations at a given pressure grow near condensation) without loosening the
   limit statement.
3. Add "away from condensation" to the Key idea: correct but redundant with "low pressure", and it lengthens the
   sentence that feeds the chapter summary.

### PC-005 — "measured" for reference-EOS and evaluated values (P1.16(b) and about 40 places in Chapters 0–25)

Many values the book calls "measured" are evaluated reference data: NIST reference equations of state (WebBook),
IAPWS formulations, evaluated correlations. They reproduce the measurements within their stated uncertainty, but a few
comparisons use the same EOS on both sides (P1.16(b): B fitted to the argon isotherm, then checked against a density
from that isotherm). Which labeling convention should version 2 use?

1. **Recommended: one sentence plus local fixes.** In the front matter's statement on data sources (and the
   introduction to the data collections): "Values called measured include evaluated reference data, such as
   reference equations of state and IAPWS formulations, which represent the measurements within their stated
   uncertainty." Then change only the places where a comparison is circular or where the label misleads a calculation:
   P1.16(b) and C1.6(c) ("reference density" and one clause saying the comparison checks the truncation on the same
   data), Table 1.4 note (H₂ as normal hydrogen, R09), and the instances the other groups find of the same kind.
   About 10 local edits, no page change.
2. Relabel every instance ("from the reference equation of state", "IAPWS value", "evaluated"): precise, but about
   40 edits in captions, alt text, long descriptions and solutions across many chapters, with a real risk of clumsy
   prose and of drifting between chapters.
3. Leave as is: simplest, but P1.16(b)-type circular comparisons then teach students that a model was tested against
   experiment when it was tested against the same fit.

### PC-832 — Figure 1.9 (Leiden photograph), caption year

The caption says the photo was taken "in Leiden in 1908" (registry `history.onnes-vdw-photo-1908`, from a University
of Amsterdam page). The reviewer reports that Leiden's own photographic catalog (item 095) and two scholarly
reproductions date this sitting to 1911; I could not open Leiden's scan to confirm. The year also bears on the US
public-domain question that remains a release blocker (os_queue #1). How should the caption read?

1. **Recommended: drop the year.** "Heike Kamerlingh Onnes (left) and Johannes Diderik van der Waals (right) beside
   the helium liquefier in Leiden." Keep the checked 1908 date for the first liquefaction in the prose
   (ch01_04.tex:179), record both dates and their sources in the registry, and leave the image's license status and
   release blocker as they are.
2. Use "1911, as Leiden's catalog dates it", after an agent confirms the catalog entry and adds it to the registry.
3. Keep 1908: supported only by the UvA page and Commons, against Leiden's own catalog.
