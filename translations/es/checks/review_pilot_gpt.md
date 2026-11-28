# External reading of the Spanish pilot (ChatGPT, pasted by OS, 2026-11-24)

OS ran the three fixed pilot PDFs (`es_fix10_04.pdf`, `es_fix14_01.pdf`, `es_fix25_01.pdf`) through ChatGPT with the
prompt "native Spanish-speaking professor of physical chemistry in Latin America; flag only real problems; quote, say
what is wrong, give a better phrasing; list the 5 most frequent patterns". Per project practice these are suggestions,
not orders (review triage scope). The pilot sections are translated again from English 2.1 in the full run, so the
findings are used as patterns for the rules and the checker, not applied to the pilot files.

Summary of its findings (its tables are kept in the session transcript of 2026-11-24, about 17:45 ET):

- Register: no problems (nosotros in the text, usted in exercises).
- 10.4: 5 items: "la dependencia de la temperatura" (which quantity), "en cada una con metano de los dos recipientes"
  (reads as mixed), the apposition "la pendiente es −Ea/R, una energía que pertenece a la velocidad" (identifies the
  slope with an energy), "entra completo en el resultado" (calque), "un ajuste solo por los siete puntos" (reads as
  "through").
- 14.1: 6 items: "la mayor parte del resto de la parte III la resuelve" (clumsy), "la onda es más corta / el doble de
  larga" (wavelength vs. extent), "una magnitud que actúa sobre una función" (say operador), "seguido en un solo punto,
  el giro traza un círculo" (points of space vs. values of Ψ), "cuántas veces |Ψ|² … supera al del segundo" (excess
  vs. ratio), "está en una suma de los dos estados" (say superposición). Plus the untranslated opener (title, Why it
  matters, prior knowledge).
- 25.1: 8 items: "un estado … contiene moléculas en proporción a", "colisiones energéticas" (threshold missing),
  "microestados que realizan una configuración" (calque; "corresponden a"), "un salto de un kBT cuesta el factor 2.72"
  (what changes, multiply or divide), "las poblaciones se acercan al cociente" (the ratio of populations does),
  "sus cuatro poblaciones más bajas" (lowest levels, not smallest populations), "si cada uno de los dos estados es un
  estado único" (level vs. state), "moléculas enteras" (integer populations). Plus the untranslated opener.

Its five patterns:
1. Verb combinations that sound translated (realizar una configuración, entrar completo, estar en una suma).
2. Referents or quantities misidentified (slope as an energy, populations vs. their ratio, rotating "points").
3. Incomplete translation (titles, headers, opener blocks in English).
4. Terms not precise enough (magnitud for operador, estado vs. nivel, colisiones energéticas).
5. Quantitative phrasings open to another reading (onda más larga, moléculas enteras, cuántas veces supera, cuesta el
   factor).

Orchestrator's notes: several items repeat an ambiguity of the English (2.1) wording ("costs a factor", "a sum of the
two states", "lowest four populations", "energetic collisions"); those go to the English 2.2 candidate list rather
than being fixed only in Spanish. A few proposals change content (10.4 example: "the errors of both affect directly"
is not what the English says); the checker keeps the English meaning.
