# Notizen für OS, Kapitel 24

Übersetzer Kapitel 24 (Claude Opus 5.5, claude-opus-5-5), 2026-11-22. Stellen, an denen ich unsicher war; jeweils
meine Wahl und ein Satz Begründung.

1. **EPR heißt durchgehend ESR** (Termbank: „Elektronenspinresonanz (ESR)", einmal „(EPR)"). Bei der Definition in 24.3
   steht „\term{Elektronenspinresonanz} (ESR), auch elektronenparamagnetische Resonanz (EPR) genannt", die Umkehrung des
   englischen Satzes. Folge: Abschnittstitel „Puls-NMR, MRT und ESR", „ESR-Spektrometer", „ESR-Linie", ebenso in den
   Bildtexten von Abbildung 24.7 (ch24_03_epr).
2. **„Relaxationsrate", „Rate" für 1/T₁ und für die Relaxivität** (24.3, Kontrastmittel, Kasten „Gadolinium",
   Lösung zur Übung prc-ch24-pul-agent). stil_de.md §3 sagt „nie Rate"; in der deutschen NMR- und MRT-Literatur ist
   „Relaxationsrate R₁ = 1/T₁" aber der eingeführte Begriff, „Relaxationsgeschwindigkeit" fände eine Dozentin seltsam.
   Wenn OS die Regel streng will: überall „Relaxationsgeschwindigkeit".
3. **„magnetogyric ratio, also called the gyromagnetic ratio"** → nur „das \term{gyromagnetische Verhältnis}". Die
   Termbank sperrt „magnetogyrisch"; der Zusatz „auch … genannt" hätte im Deutschen zweimal dasselbe Wort genannt.
4. **Englische Erklärungen bei der ersten Verwendung** (stil_de.md §3b, §4a): „chemische Verschiebung (engl. *chemical
   shift*)", „Magnetresonanztomographie (MRT; engl. *magnetic resonance imaging*, MRI)", „$\nu_\mathrm{ref}$ … (ref von
   engl. *reference*, Referenz)". Das englische „ppm (parts per million)" wurde zu „ppm (von engl. *parts per million*,
   Millionstel)". „Longitudinale Relaxation" ohne „engl." (vom Orchestrator gestrichen), aber mit „Spin-Gitter-Relaxation"
   wie im Englischen und in der Termbank.
5. **„downfield"** → „Tieffeld", „zu tieferem Feld", „weiter im Tieffeld" (der übliche deutsche NMR-Jargon); der
   englische Satz „chemists still call the left side … downfield" wird „… noch immer ‚Tieffeld'".
6. **Index $B_\mathrm{c}$ (Mitte des ESR-Musters, Abbildung 24.7)** beibehalten; er steht nicht in der Tabelle von
   stil_de.md §4a und liest sich lateinisch (centrum). Falls OS buchinterne englische Indizes ganz meidet: $B_\mathrm{M}$.
   Ebenso $k_\mathrm{c}$ (Koaleszenz) und $t_\mathrm{p}$ (Puls), die im Deutschen passen; $T_{1,\mathrm{w}}$,
   $T_{1,\mathrm{g}}$ (white, gray) bleiben, weil w = weiß und g = grau auch deutsch stimmen.
7. **„benchtop spectrometer"** → „Tischspektrometer", „Tischgerät", „Tischmagnet"; **„flip angle"** → „Kippwinkel" (die
   MRT-Literatur sagt oft „Flipwinkel"; „Kippwinkel" passt zu „kippen" im Text).
8. **Medizinische Wörter**: „cerebrospinal fluid" einmal „Gehirn-Rückenmarks-Flüssigkeit (Liquor)", danach „Liquor";
   „gray/white matter" = „graue/weiße Substanz"; „cortex" = „Großhirnrinde"; „barrier between blood and brain" =
   „Schranke zwischen Blut und Gehirn" (wie das Englische, nicht der Fachbegriff „Blut-Hirn-Schranke").
9. **TikZ-Beschriftung „B0 static field"** (ch24_03_frame): Das Gerüstwerkzeug führte sie als „ohne englische Wörter";
   ich habe sie trotzdem in `strings/ch24_03.py` übersetzt („statisches Feld"). Hinweis für die Werkzeuge: Die Erkennung
   übersieht englische Wörter, die zwischen `\\` stehen.
10. **„turning point" in der Vertiefungsaufgabe chl-ch24-pul-optimum** → „Extremstelle", nicht „Umkehrpunkt" (Termbank G), weil hier ein
    Maximum einer Funktion gemeint ist und kein klassischer Umkehrpunkt.
