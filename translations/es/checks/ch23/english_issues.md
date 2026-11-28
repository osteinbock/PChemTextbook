# English source issues, Chapter 23 (translator, es_tr23, 2026-11-24)

Source: `book/src/ch23_*.tex` at commit 0130b9a0 (English 2.1).

No source errors found: signs, numbers, references and `\val` keys were read while translating, and nothing needed
correcting. The German translator of this chapter (2026-11-22) also found none.

One wording note, not an error (R43c "source wording?"):

- `ch23_02.tex:162-163`: "the time in which the excited population falls by the factor e". The Spanish says the
  population *disminuye en un factor e* (decreases by a factor e, e > 1), which is what the sentence means; the English
  is fine for an English reader.

## From the language check (checker_es, 2026-11-24; added by the fixer, es_fix23)

Candidates for English 2.2, wording only, no errors:

- `ch23_02.tex:352`: "The efficiency changes between about half and twice $R_0$" names the efficiency where the
  range is one of distances (for example "changes over distances between about half and twice $R_0$"). The Spanish
  now says the range of distances (flag E8).
- `ch23_02.tex:61-63`: "the forces that couple two states without light act on the charges of the electrons as well"
  leaves implicit the point (these forces, like light, act only on the charges and so cannot flip a spin). The Spanish
  follows the English unchanged.
- The checker agrees with the translator's note on `ch23_02.tex:162-163` above: no change needed.
