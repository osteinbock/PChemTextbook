# Editor log: flags on the In practice box on Bragg's law (Section 13.4, OS 2026-11-22)

Flags: `work/v2/flags/bragg_{science,numbers,style,build}.json`. Short book `sandboxes/bragg13`.

| flag | decision | reason | change |
| --- | --- | --- | --- |
| science S1 | accept | compute/out was written before the last edit of `s134-fb-long` | script rerun; output regenerated and committed |
| numbers N1 | accept | same as science S1 | same |
| numbers N2 | accept | the source gives 1958 as the year of publication | "obtained … by X-ray analysis" → "published … obtained by X-ray analysis" |
| style S1 | accept | "crucial" is on the words-to-avoid list; 42 words | sentence split; "key clues" |
| style S2 | accept | the equation chain separated "the planes" from "apart" | "we find the spacing of the planes, d = … = 0.282 nm, which …" |
| style S3 | accept | the new figure shifts the later figure numbers of the chapter | ch13 letter lines 8, 74, 110, 199 renumbered |
| style S4 | reject | Section 13.4 itself writes "the Nobel Prize in Physics of 1929", "of 1937", "of 1986"; the box follows its section. "Reached the molecules of life" is plain enough and leads into the two examples | none |
| style S5 | accept | "comparable to" is the section's own phrase | "wavelengths comparable to the distances between atoms" |
| style S6 | defer to OS | 13.4 now has five boxes against "at most about four"; OS approved this box | none; noted for OS |
| style S7 | accept | letter omitted the Nobel sentence and the reworded sentence; the figure stands before the box | letter rewritten |
| build | none | 0 flags | none |
