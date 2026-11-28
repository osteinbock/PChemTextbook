# Chapter 25: suspected issues in the English source (translator es_tr25, 2026-11-24)

English 2.1, commit 0130b9a0. No error of science found. Nothing was changed in `book/`; the Spanish states what the
section means (R43c). The pilot's 25.1 item (prc-ch25-bol-solvent, "two states") is fixed in 2.1.

| File:line | English | Issue | Spanish |
| --- | --- | --- | --- |
| book/src/ch25_01.tex:16, 279 | "whose number of microstates falls by the factor exp(−Δε/(k_BT))" | source wording? (pilot S25-1) A fall "by" a factor below 1 does not say multiply or divide. Candidate: "is multiplied by the factor …". | *disminuye, multiplicándose por el factor …* |
| book/src/ch25_01.tex:346-348 | "A step of one k_BT costs the factor 2.72" | source wording? (external reading) The quantity and the direction are left to the reader. Candidate: "each k_BT the surroundings give up divides their count by 2.72". | *en un salto de un k_BT el número de microestados del entorno se divide por el factor 2.72* |
| book/src/ch25_01.tex:9 | "the share of energetic collisions" | source wording? (external reading) Meant: collisions above the threshold energy. | *colisiones con energía suficiente* |
| book/src/ch25_01.tex:421 | "none of its four lowest populations" | source wording? (external reading) Reads as the four smallest populations; meant: the populations of the four lowest levels. | *la población de ninguno de sus cuatro niveles más bajos* |
| book/src/ch25_01.tex:127 | "seven whole molecules cannot follow a smooth curve" | source wording? "whole molecules" = integer populations. | *con solo siete moléculas las poblaciones, que son números enteros, no pueden seguir una curva suave* (fixer, E2) |
| book/src/ch25_04.tex:398-399 | "In between lies a peak, the Schottky heat capacity, also called the two-level heat capacity." | source wording? (checker es, ch25) The apposition names the peak itself the heat capacity; the peak is usually the Schottky anomaly. Candidate: "In between lies a peak, the Schottky anomaly; the contribution itself is the Schottky, or two-level, heat capacity." | as the English |
| book/src/ch25_03.tex:115 | "make Λ shorter, in proportion to (mT)^(−1/2)" | source wording? (checker es, ch25) Says the shortening, not Λ, is proportional. Candidate: "make Λ shorter, since Λ is proportional to (mT)^(−1/2)". | as the English |
