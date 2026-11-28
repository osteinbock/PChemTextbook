# Notes for OS, Chapter 15 (Spanish full run)

Translator of Chapter 15 (Claude Opus 5.5, `claude-opus-5-5`, high effort), job es_tr15, 2026-11-24. Source: English
2.1 (commit 0130b9a0). Each item: my choice, one line of reason. Open term-base rows were used as their Preferred form.

1. **Regional equivalents named once** (R11, at the `\term`, rows of section 15): *condición de frontera* (15.1),
   *modelo de electrones libres* (15.1), *microscopio de barrido por efecto túnel* (15.2), *constante elástica*
   (15.3). A grep of `src/ch*.tex` found none of them named in an earlier chapter.
2. **Acronyms** (R59c): STM gets "(del inglés \en{scanning tunneling microscope})", because the letters do not
   match the Spanish name, as the English text itself introduces "or STM". HOMO and LUMO are expanded in Spanish
   only, as the R59c example and the term base give them. No other English term is named (R59b): the German edition
   named *degeneracy* because *Entartung* is opaque; Spanish *degeneración* is transparent.
3. **Subscript x_tp → $x_\mathrm{r}$** (punto de retorno; estilo_es §6a, row open for the native reviewer), used
   throughout 15.3 and its items. It reads as Spanish, so no explanation is added; a source comment marks it.
4. **"Gap"** is translated by what it is: *separación* between levels and between HOMO and LUMO; *banda prohibida*
   for a semiconductor (term base; "gap" in the text is to be avoided); *separación* (de vacío) for the STM gap.
5. **"Bulk"** (crystal, band gap) = *cristal macroscópico*, *material macroscópico*; *masivo* and *en bulto* read as
   calques.
6. **Tunneling as a verb** = *atravesar (una barrera) por efecto túnel*; "tunneling current" = *corriente túnel*;
   "hydrogen tunneling" = *transferencia de hidrógeno por efecto túnel*. Spanish has no settled verb (*tunelear* is
   slang); the term base's *efecto túnel* is kept as the noun.
7. **Spring** = *resorte* (Latin America, understood in Spain, which also says *muelle*); proposed in terms_new.md.
8. **Names**: Aleksey Yekimov kept in the English transliteration (R49: names unchanged), though Spanish media write
   *Alekséi Ekímov*. The Nobel citations are given in Spanish within Spanish quotation marks, as other chapters do.
9. **Cyanine names**: *colorante de oxacarbocianina*, *grupo metino*, *cianina de trimetino / pentametino /
   heptametino*, *colorante de trimetino*. Spanish usage varies (*trimetincianina*); a native chemist should confirm.
10. **"Turns over N times a second"** = *completa N ciclos catalíticos por segundo*; "turnover" as a quantity =
   *número de recambio* (term base). *Soybean lipoxygenase-1* = *lipoxigenasa-1 de soja* (*soya* in Mexico and
   Colombia; *soja* is the form of the biochemistry literature).
