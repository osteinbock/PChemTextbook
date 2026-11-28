# English issues, Chapter 26 (translator es_tr26, 2026-11-24)

Source: English 2.1, `book/src` at commit 0130b9a0. Suspected errors or ambiguities in the English; the Spanish
translates what is meant (estilo_es.md R43c). Nothing here changes the science.

| File:line (English) | Kind | English | Note | Spanish |
| --- | --- | --- | --- | --- |
| ch26_01.tex:13 | source wording? | "a real gas, however, is a crowd" | "real gas" here means an actual gas, not a non-ideal one, which the book's own term "real gas" names (Section 1.3) | *en un gas, en cambio, las moléculas forman una multitud* |
| ch26_01.tex:116-118 | source wording? | "differentiating the sum gives −⟨E²⟩" | strictly the derivative of the sum times 1/Q gives −⟨E²⟩; the sentence reads correctly only with the factor 1/Q of the product rule in mind | translated as written |
| ch26_02_solutions.tex (prc-ch26-ent-co (b)) | markup | `${}=\val{s262-co-frac}\%$` puts `\%` inside math | harmless in English; babel-spanish needs `\%` outside math, so the Spanish moves it out. Same in ch26_03_solutions.tex (chl-ch26-equ-oxygen, three times) | `$…$\,\%` |
